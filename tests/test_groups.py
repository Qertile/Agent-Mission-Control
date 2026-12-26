"""Groups (amc_groups.py): three AMCs on 127.0.0.2/3/4, real HTTP between them, nothing saved."""
import functools
import http.client
import importlib.util
import threading
import time
import types
import unittest
from http.server import ThreadingHTTPServer

from helpers import amc_web, api
import amc_groups
import remote

NAMES = {'127.0.0.2': 'A', '127.0.0.3': 'B', '127.0.0.4': 'C'}
METHODS = ('create_group', 'invite_to_group', 'remove_from_group', 'leave_group', 'join_requests',
           'answer_join', 'group_candidates', '_group_result')


def connecting_from(ip):
    """http.client as seen from `ip`: Tailscale sends from the computer's own address."""
    return types.SimpleNamespace(client=types.SimpleNamespace(
        HTTPConnection=functools.partial(http.client.HTTPConnection, source_address=(ip, 0))))


class Groups(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old_names = remote.tailscale_names
        remote.tailscale_names = lambda: dict(NAMES)
        cls.got, cls.amc, cls.servers = [], {}, []
        for ip, name in NAMES.items():
            s = api(methods=METHODS)
            s._set_config = (lambda s: lambda k, v: s._config.__setitem__(k, v) if v else s._config.pop(k, None))(s)
            s.remote_access = dict
            s._peer_deliver = (lambda ip: lambda msg, via, group=False, addr=None: cls.got.append((ip, msg['to'], msg['text'])))(ip)
            spec = importlib.util.spec_from_file_location('amc_groups_' + ip, amc_groups.__file__)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            mod.http = connecting_from(ip)
            mod.socket = types.SimpleNamespace(gethostname=lambda name=name: name)
            s.groups = mod.Groups(s)
            s.groups.me = lambda ip=ip, name=name: {'name': name, 'address': ip}
            s.groups.start = lambda: None
            try:
                server = ThreadingHTTPServer((ip, remote.PORT), remote.handler(s, {'token': 'T'}, '.'))
            except OSError as e:
                cls.tearDownClass()
                raise unittest.SkipTest(f'cannot listen on {ip}: {e}')
            threading.Thread(target=server.serve_forever, daemon=True).start()
            cls.servers.append(server)
            cls.amc[name] = s

    @classmethod
    def tearDownClass(cls):
        remote.tailscale_names = cls.old_names
        for server in cls.servers:
            server.shutdown()
            server.server_close()

    def members(self, name, group='Home'):
        g = self.amc[name].groups.get(group)
        return [m['name'] for m in g['members']] if g else None

    def invite(self, who, ip, allow=True):
        A = self.amc['A']
        self.assertFalse(A.invite_to_group('Home', ip).get('error'))
        code = self.amc[who].join_requests()[0]['code']
        self.assertIsNone(self.amc[who].answer_join(code, allow)['error'])
        time.sleep(0.3)

    def test_group(self):
        A, B, C = (self.amc[n] for n in 'ABC')
        self.assertFalse(A.create_group('Home').get('error'))
        self.assertEqual({d['address'] for d in A.group_candidates('Home')}, {'127.0.0.3', '127.0.0.4'})
        self.invite('B', '127.0.0.3')
        self.assertEqual(self.members('B'), ['A', 'B'])
        self.invite('C', '127.0.0.4', allow=False)
        self.assertIsNone(self.members('C'))
        self.invite('C', '127.0.0.4')
        self.assertEqual([self.members(n) for n in 'ABC'], [['A', 'B', 'C']] * 3)
        # A message by computer/tab, from B to C.
        amc_web.http = connecting_from('127.0.0.3')
        try:
            err, reached = amc_web.Api._net_send(B, {'to': 'CDC', 'text': 'hi', 'from': 't', 'device': 'B'},
                                                 *B.groups.address_of('C'))
            self.assertEqual((err, reached), (None, True))
            self.assertEqual(self.got[-1], ('127.0.0.4', 'CDC', 'hi'))
            # A wrong invitation code is refused.
            self.assertEqual(amc_groups.call('127.0.0.2', '/api/group/accept', {'code': 'x'})[0], 403)
            # C removed: its group is gone, and its old key no longer works.
            key = A.groups.get('Home')['key']
            A.remove_from_group('Home', '127.0.0.4')
            time.sleep(0.3)
            self.assertIsNone(self.members('C'))
            amc_web.http = connecting_from('127.0.0.4')
            err, _ = amc_web.Api._net_send(C, {'to': 'CDC', 'text': 'x', 'from': 't', 'device': 'C'}, '127.0.0.3', key)
            self.assertIn('does not have this one', err)
        finally:
            amc_web.http = http
        # B leaves.
        B.leave_group('Home')
        time.sleep(0.3)
        self.assertEqual(self.members('A'), ['A'])


if __name__ == '__main__':
    unittest.main()
