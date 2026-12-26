"""⚙ → Remote Access → Direct link and Bluetooth backup: computers linked once and kept."""
import json
import os
import unittest

from helpers import amc_web, api, temp_here

PEERS = ('_peers', '_save_peers', 'set_peer', 'use_peer', 'forget_peer', 'remote_access',
         '_bt_peers', '_save_bt', 'set_bluetooth', 'use_bluetooth', 'forget_bluetooth', 'groups')


class LinkedComputers(unittest.TestCase):
    def setUp(self):
        self.here = temp_here(self)
        config = {'peer': {'address': '100.83.31.69', 'token': 'Q'},
                  'bluetooth': {'peer': 'E8:48:B8:C8:20:00', 'channel': 11, 'peerChannel': 8}}
        with open(os.path.join(self.here, 'hud-config.json'), 'w') as f:
            json.dump(config, f)
        self.s = api(config, self.here, PEERS)
        self.s.remote_access = lambda: {'peers': self.s._peers(), 'btPeers': self.s._bt_peers()}

    def saved(self):
        with open(os.path.join(self.here, 'hud-config.json')) as f:
            return json.load(f)

    def test_old_single_peer_joins_the_list(self):
        self.assertEqual([p['address'] for p in self.s._peers()], ['100.83.31.69'])

    def test_link_use_forget(self):
        self.s.set_peer('100.73.214.79', 'M')
        self.assertEqual(self.saved()['peer'], {'address': '100.73.214.79', 'token': 'M'})
        self.s.use_peer('100.83.31.69')
        self.assertEqual(self.saved()['peer']['token'], 'Q')          # its own token, kept
        self.s.set_peer('100.73.214.79', '')                         # no token: the kept one
        self.assertEqual({p['address']: p['token'] for p in self.saved()['peers']}['100.73.214.79'], 'M')
        self.assertEqual(self.saved()['peer']['address'], '100.73.214.79')   # linking makes it the one in use
        self.s.forget_peer('100.83.31.69')                           # not the one in use: it stays
        self.assertEqual(self.saved()['peer']['address'], '100.73.214.79')
        self.s.forget_peer('100.73.214.79')                          # the one in use: none is
        self.assertNotIn('peer', self.saved())
        self.assertNotIn('peers', self.saved())

    def test_refusals(self):
        self.assertIn('error', self.s.set_peer('100.87.123.51', ''))
        self.assertIn('error', self.s.use_peer('1.2.3.4'))
        self.assertIn('error', self.s.set_bluetooth('xx', 11, 8))
        self.assertIn('error', self.s.set_bluetooth('AA:BB:CC:DD:EE:FF', 11, 31))

    def test_bluetooth_list(self):
        self.s.set_bluetooth('aa:bb:cc:dd:ee:ff', 11, 9)
        self.assertEqual(self.saved()['bluetooth'], {'peer': 'AA:BB:CC:DD:EE:FF', 'channel': 11, 'peerChannel': 9})
        self.s.use_bluetooth('E8:48:B8:C8:20:00')
        self.assertEqual(self.saved()['bluetooth']['peerChannel'], 8)    # its own channel
        self.s.forget_bluetooth('E8:48:B8:C8:20:00')
        self.assertEqual(self.saved()['bluetooth'], {'channel': 11})     # off; this one's channel kept


class RemoteDesktopLink(unittest.TestCase):
    def test_url(self):
        s = api({'peers': [{'name': 'MSI', 'address': '100.73.214.79', 'token': 'T'}]},
                methods=('open_remote_desktop', '_peers'))
        opened = []
        s.open_url = opened.append
        s.open_remote_desktop('100.73.214.79')
        s.open_remote_desktop('100.118.21.10')
        self.assertEqual(opened, ['http://100.73.214.79:8771/#t=T', 'http://100.118.21.10:8771/'])
        self.assertTrue(s.open_remote_desktop('x; rm -rf'))             # not an address: refused


if __name__ == '__main__':
    unittest.main()
