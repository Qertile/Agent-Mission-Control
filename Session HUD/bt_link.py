"""The Bluetooth link between two computers' AMCs, for their sessions to message each other.

Each AMC listens on an RFCOMM channel (CHANNEL, or "channel" in hud-config.json) and takes
connections only from the paired computer named in hud-config.json:

    "bluetooth": {"peer": "AA:BB:CC:DD:EE:FF", "channel": 11, "peerChannel": 8}

"channel" is the one this computer listens on, "peerChannel" the one the other listens on
(it defaults to "channel"), so each is the other's crosswise. Working pair (2026-12-05): Linux
11 / 8, Windows 8 / 11. Windows connecting to Linux's channel 7 failed with WinError 10048
(address in use) whatever Windows listened on, with nothing but AMC on Linux's 7; why is not
known, so 7 is better left out.

A message is one line of JSON each way: {"to", "text", "from", "device"} in, {"error"} back,
once the receiving AMC has typed it into its tab (amc_web.py, Api.send) or failed to.
peer_send.py hands a message to this computer's AMC, which sends it with ask().
"""

import json
import socket
import subprocess
import sys
import threading
import time
from collections import deque

CHANNEL = 7
WAIT = 150          # the other AMC may wake a hibernating tab first: up to 90 s for its prompt
LIMIT = 1_000_000   # bytes of one message line

# For the tab bar's ⇄ mark (amc_web.py, _bt_view): the latest messages each way, newest last,
# and the other computer's name once a message or an answer has told it.
events = deque(maxlen=20)
peer_name = {'name': None}
moving = {'out': 0, 'in': 0}        # messages on their way now, each way (the mark's arrows)
moving_to = {}                      # the same by the other computer's Tailscale address
_moving_lock = threading.Lock()


def _move(way, step, addr=None):
    with _moving_lock:
        moving[way] += step
        if addr:
            moving_to[(way, addr)] = moving_to.get((way, addr), 0) + step


def _note(way, tab, err, device=None, via='Bluetooth', addr=None):
    """`addr`: the other computer's Tailscale address (a group member's, or the one in use);
    None over Bluetooth, which is only ever the one in use."""
    if device and not addr:
        peer_name['name'] = str(device)
    events.append({'at': time.time(), 'way': way, 'tab': str(tab or ''), 'error': err, 'via': via,
                   'addr': addr, 'device': str(device) if device else None})


def peer_channel(conf):
    """The channel the other computer listens on (hud-config.json "bluetooth")."""
    return conf.get('peerChannel', conf.get('channel', CHANNEL))


def paired_names():
    """{Bluetooth address: name} of the devices paired with this computer, or {}."""
    names = {}
    try:
        if sys.platform == 'win32':
            import winreg
            root = r'SYSTEM\CurrentControlSet\Services\BTHPORT\Parameters\Devices'
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, root) as key:
                for i in range(winreg.QueryInfoKey(key)[0]):
                    mac = winreg.EnumKey(key, i)
                    with winreg.OpenKey(key, mac) as dev:
                        name = winreg.QueryValueEx(dev, 'Name')[0]
                    addr = ':'.join(mac[j:j + 2] for j in range(0, 12, 2)).upper()
                    names[addr] = name.rstrip(b'\0').decode('utf-8', 'replace') if isinstance(name, bytes) else str(name)
        else:
            out = subprocess.run(['bluetoothctl', 'devices', 'Paired'], capture_output=True, text=True, timeout=10).stdout
            for line in out.splitlines():
                parts = line.split(' ', 2)
                if len(parts) == 3 and parts[0] == 'Device':
                    names[parts[1].upper()] = parts[2].strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return names


def _family():
    if not hasattr(socket, 'AF_BLUETOOTH'):
        raise OSError('this Python has no Bluetooth sockets')
    return socket.AF_BLUETOOTH, socket.SOCK_STREAM, socket.BTPROTO_RFCOMM


def _read_line(sock):
    data = b''
    while not data.endswith(b'\n'):
        chunk = sock.recv(65536)
        if not chunk:
            break
        data += chunk
        if len(data) > LIMIT:
            raise ValueError('message too long')
    return json.loads(data.decode('utf-8'))


def _write_line(sock, obj):
    sock.sendall(json.dumps(obj).encode('utf-8') + b'\n')


def serve(peer, deliver, channel=CHANNEL, family=None, address=None):
    """Listens for the other AMC on its own thread. deliver(msg) types the message in and
    returns None or what went wrong, which goes back to the sender. A connection from any
    other device is closed unread. `family` and `address` are for tests."""
    fam = family or _family()
    server = socket.socket(*fam)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(address or (getattr(socket, 'BDADDR_ANY', '00:00:00:00:00:00'), channel))
    server.listen(2)

    def handle(conn, addr):
        with conn:
            if family is None and str(addr[0]).upper() != peer.upper():
                return
            msg = {}
            _move('in', 1)
            try:
                msg = _read_line(conn)
                err = deliver(msg)
            except (OSError, ValueError) as e:
                err = f'bad message: {e}'
            finally:
                _move('in', -1)
            _note('in', f"{msg.get('from') or '?'} → {msg.get('to') or '?'}", err, msg.get('device'))
            try:
                _write_line(conn, {'error': err, 'device': socket.gethostname()})
            except OSError:
                pass

    def loop():
        while True:
            try:
                conn, addr = server.accept()
            except OSError:
                return
            threading.Thread(target=handle, args=(conn, addr), daemon=True).start()
    threading.Thread(target=loop, daemon=True).start()
    return server


def ask(peer, msg, channel=CHANNEL, family=None, address=None):
    """Sends `msg` to the other AMC and waits for its answer: None, or what went wrong."""
    device = None
    _move('out', 1)
    try:
        with socket.socket(*(family or _family())) as sock:
            sock.settimeout(20)
            sock.connect(address or (peer, channel))
            sock.settimeout(WAIT)
            _write_line(sock, msg)
            answer = _read_line(sock)
            err, device = answer.get('error'), answer.get('device')
    except socket.timeout:
        err = 'no answer over Bluetooth (is the other computer on, with AMC running, in range?)'
    except (OSError, ValueError) as e:
        err = f'Bluetooth: {e}'
    finally:
        _move('out', -1)
    _note('out', f"{msg.get('from') or '?'} → {msg.get('to') or '?'}", err, device)
    return err
