"""Groups of computers whose AMCs may message each other over Tailscale (⚙ → Remote Access → Groups).

A group is kept in each member's hud-config.json, "groups":

    {"name": "Home", "key": "<secret>", "version": 3,
     "members": [{"name": "Prestige-13", "address": "100.112.90.36"}, ...]}

Only a member may message another: the receiver checks both the group's key and that the
sender's Tailscale address is a member's (Tailscale vouches for the address). A member joins
by invitation: on one computer, Add computer lists the AMCs on the Tailscale network; the one
picked is asked, in its AMC, to Allow or Deny; Allow fetches the group from the one that asked,
with a one-time code. Every change (join, remove, leave) raises "version" and goes to every
member; an AMC also asks the members for the group at start and every 10 minutes, keeping the
highest version, so one that was off catches up. A member removed loses the group at once
when it is reached, and is refused anyway, its address no longer a member's.

The messages go to remote.py on the other computer (port remote.PORT): /api/hello (no secret:
just that it is an AMC, and its name), /api/group/invite, /api/group/accept, /api/group/sync
and /api/group/message (these two with the group's key).
"""

import http.client
import json
import secrets
import socket
import threading
import time

import remote

TIMEOUT = 5


def call(address, path, body=None, key=None, timeout=TIMEOUT):
    """POST (or GET without a body) to the AMC at `address`: (status, answer); status 0 when
    it cannot be reached."""
    try:
        conn = http.client.HTTPConnection(address, remote.PORT, timeout=timeout)
        headers = {'Content-Type': 'application/json'}
        if key:
            headers['X-AMC-Group-Key'] = key
        if body is None:
            conn.request('GET', path, headers=headers)
        else:
            conn.request('POST', path, json.dumps(body).encode('utf-8'), headers)
        r = conn.getresponse()
        data = r.read()
        conn.close()
        try:
            return r.status, json.loads(data or b'{}')
        except ValueError:
            return r.status, {}
    except OSError as e:
        return 0, {'error': str(e)}


class Groups:
    def __init__(self, api):
        self.api = api
        self.lock = threading.RLock()
        self.invites = {}      # code: {group, address, at}, the ones this computer sent
        self.requests = []     # invitations to this computer, waiting for Allow or Deny

    # --- this computer and the kept groups ---

    def me(self):
        return {'name': socket.gethostname(), 'address': remote.tailscale_ip() or ''}

    def all(self):
        return [g for g in (self.api._config.get('groups') or []) if g.get('name')]

    def get(self, name):
        return next((g for g in self.all() if g['name'].lower() == str(name).lower()), None)

    def _store(self, group, drop=False):
        with self.lock:
            rest = [g for g in self.all() if g['name'].lower() != group['name'].lower()]
            self.api._set_config('groups', rest if drop else rest + [group])

    def _member(self, group, address):
        return any(m['address'] == address for m in group.get('members') or [])

    def _push(self, group, to=None):
        """The group, as it is now, to every member but this computer (and to `to` too)."""
        mine = self.me()['address']
        targets = {m['address'] for m in group['members']} | set(to or [])
        for address in targets - {mine}:
            threading.Thread(target=call, args=(address, '/api/group/sync', {'group': group}, group['key']),
                             daemon=True).start()

    def _change(self, group, members):
        group = {**group, 'members': members, 'version': int(group.get('version') or 0) + 1}
        self._store(group)
        return group

    # --- what the page asks (amc_web.Api passes these on) ---

    def view(self):
        mine = self.me()['address']
        return [{'name': g['name'], 'members': [{**m, 'me': m['address'] == mine} for m in g['members']]}
                for g in self.all()]

    def create(self, name):
        name = str(name or '').strip()
        if not name:
            return 'a group needs a name'
        if self.get(name):
            return f'there is a group {name} already'
        me = self.me()
        if not me['address']:
            return 'Tailscale is not up on this computer'
        self._store({'name': name, 'key': secrets.token_urlsafe(24), 'version': 1, 'members': [me]})
        return None

    def candidates(self, name):
        """The AMCs on the Tailscale network that are not in the group yet: [{name, address}]."""
        group = self.get(name) or {'members': []}
        mine = self.me()['address']
        found, threads = [], []

        def probe(address, tsname):
            status, answer = call(address, '/api/hello', timeout=2)
            if status == 200 and answer.get('amc'):
                found.append({'name': answer.get('name') or tsname, 'address': address})
        for address, tsname in remote.tailscale_names().items():
            if '.' in address and address != mine and not self._member(group, address):
                threads.append(threading.Thread(target=probe, args=(address, tsname), daemon=True))
        for t in threads:
            t.start()
        for t in threads:
            t.join(3)
        return sorted(found, key=lambda d: d['name'].lower())

    def invite(self, name, address):
        group = self.get(name)
        if not group:
            return f'no group {name}'
        code = secrets.token_urlsafe(16)
        with self.lock:
            self.invites[code] = {'group': group['name'], 'address': address, 'at': time.time()}
        status, answer = call(address, '/api/group/invite',
                              {'group': group['name'], 'from': socket.gethostname(), 'code': code})
        if status == 404:
            return "its AMC is older than groups: update it"
        if status != 200:
            return answer.get('error') or f"cannot reach it (HTTP {status})"
        return None

    def answer(self, code, allow):
        with self.lock:
            req = next((r for r in self.requests if r['code'] == code), None)
            self.requests = [r for r in self.requests if r['code'] != code]
        if not req:
            return 'that invitation is gone'
        if not allow:
            return None
        status, answer = call(req['address'], '/api/group/accept', {'code': code, 'name': socket.gethostname()})
        if status != 200 or not answer.get('group'):
            return answer.get('error') or f"{req['from']} did not answer (HTTP {status})"
        self._store(answer['group'])
        return None

    def remove(self, name, address):
        """Takes a member out of the group (or this computer: it leaves the group)."""
        group = self.get(name)
        if not group:
            return f'no group {name}'
        rest = [m for m in group['members'] if m['address'] != address]
        group = self._change(group, rest)
        self._push(group, to=[address])
        if address == self.me()['address']:
            self._store(group, drop=True)
        return None

    def address_of(self, device):
        """(the member called `device` in any group: its address, and that group's key) or None."""
        for g in self.all():
            for m in g['members']:
                if m['name'].lower() == str(device).lower():
                    return m['address'], g['key']
        return None

    def sync_all(self):
        """Asks the members of each group for it, keeping the highest version."""
        mine = self.me()['address']
        for g in self.all():
            for m in g['members']:
                if m['address'] != mine:
                    status, answer = call(m['address'], '/api/group/sync', {'name': g['name']}, g['key'])
                    if status == 200 and answer.get('group'):
                        self.take(answer['group'], m['address'])

    def start(self):
        def loop():
            while True:
                try:
                    self.sync_all()
                except Exception as e:      # noqa: BLE001: the next round tries again
                    print(f'groups: {e}', flush=True)
                time.sleep(600)
        threading.Thread(target=loop, daemon=True).start()

    # --- what the other AMCs send (remote.py passes these on, with the sender's address) ---

    def invited(self, body, address):
        req = {'group': str(body.get('group', ''))[:80], 'from': str(body.get('from', ''))[:80],
               'code': str(body.get('code', ''))[:80], 'address': address, 'at': time.time()}
        if not req['group'] or not req['code']:
            return 'bad invitation'
        with self.lock:
            self.requests = [r for r in self.requests if time.time() - r['at'] < 600][-9:] + [req]
        return None

    def pending(self):
        with self.lock:
            return [{k: r[k] for k in ('group', 'from', 'address', 'code')} for r in self.requests
                    if time.time() - r['at'] < 600]

    def accepted(self, body, address):
        """The invited computer said Allow: it joins, and gets the group."""
        with self.lock:
            inv = self.invites.pop(str(body.get('code', '')), None)
        if not inv or inv['address'] != address or time.time() - inv['at'] > 900:
            return None
        group = self.get(inv['group'])
        if not group:
            return None
        member = {'name': str(body.get('name') or address)[:80], 'address': address}
        group = self._change(group, [m for m in group['members'] if m['address'] != address] + [member])
        self._push(group)
        return group

    def authorized(self, key, address, name=None):
        """The group whose key is `key` and has `address` as a member, or None."""
        for g in self.all():
            if (not name or g['name'].lower() == str(name).lower()) and secrets.compare_digest(g['key'], key or '') \
                    and self._member(g, address):
                return g
        return None

    def take(self, group, address):
        """A group as another member has it: kept when its version is higher and it came from a
        member, before or after the change; dropped here when this computer is no longer in it."""
        try:
            new = {'name': str(group['name']), 'key': str(group['key']), 'version': int(group['version']),
                   'members': [{'name': str(m['name']), 'address': str(m['address'])} for m in group['members']]}
        except (KeyError, TypeError, ValueError):
            return
        old = self.get(new['name'])
        if old and (new['version'] <= int(old.get('version') or 0) or not self._member(old, address)
                    or not secrets.compare_digest(old['key'], new['key'])):
            return
        if not old:
            return              # a group this computer was never in: only an invitation brings one
        self._store(new, drop=not self._member(new, self.me()['address']))
