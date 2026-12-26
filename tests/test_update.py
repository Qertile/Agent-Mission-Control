"""⚙ → Update (issue #7): files in the new version's way are moved aside, not a bare "Aborting"."""
import glob
import os
import shutil
import subprocess
import tempfile
import unittest

from helpers import amc_web


def git(root, *args):
    return subprocess.run(['git', '-C', root, '-c', 'user.name=t', '-c', 'user.email=t@t', *args],
                          capture_output=True, text=True, check=True)


@unittest.skipUnless(shutil.which('git'), 'no git')
class Update(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = root = folder.name
        git(root, 'init', '-q')
        with open(os.path.join(root, 'f.txt'), 'w') as f:
            f.write('one')
        git(root, 'add', '.'); git(root, 'commit', '-qm', '1'); git(root, 'tag', 'v1.0.0')
        with open(os.path.join(root, 'f.txt'), 'w') as f:
            f.write('two')
        with open(os.path.join(root, 'g.txt'), 'w') as f:
            f.write('new')
        git(root, 'add', '.'); git(root, 'commit', '-qm', '2'); git(root, 'tag', 'v1.1.0')
        git(root, 'reset', '-q', '--hard', 'v1.0.0')
        old = amc_web.core.ROOT
        amc_web.core.ROOT = root
        self.addCleanup(setattr, amc_web.core, 'ROOT', old)

        class S:
            _move_to_tag = amc_web.Api._move_to_tag
            _blocking_files = staticmethod(amc_web.Api._blocking_files)
            _git_reason = staticmethod(amc_web.Api._git_reason)
            _run_git = amc_web.Api._run_git
            _git = staticmethod(amc_web.Api._git)
            _fetch_version = staticmethod(lambda: {'tag': 'v1.1.0'})
        self.s = S()

    def read(self, *path):
        with open(os.path.join(*path)) as f:
            return f.read()

    def test_changed_and_untracked_files_in_the_way(self):
        with open(os.path.join(self.root, 'f.txt'), 'w') as f:
            f.write('mine')                              # changed here
        with open(os.path.join(self.root, 'g.txt'), 'w') as f:
            f.write('my g')                              # not tracked, a name the new version brings
        r = self.s._move_to_tag()
        self.assertTrue(r.get('restart'), r)
        self.assertIn('f.txt, g.txt', r['text'])
        self.assertEqual((self.read(self.root, 'f.txt'), self.read(self.root, 'g.txt')), ('two', 'new'))
        backup = glob.glob(os.path.join(self.root, '.update-backup', '*'))[0]
        self.assertEqual((self.read(backup, 'f.txt'), self.read(backup, 'g.txt')), ('mine', 'my g'))

    def test_reason_not_just_aborting(self):
        out = ('error: Your local changes to the following files would be overwritten by merge:\n'
               '\tx.txt\nPlease commit your changes or stash them before you merge.\nAborting')
        self.assertEqual(amc_web.Api._blocking_files(out), ['x.txt'])
        self.assertNotIn('Aborting', amc_web.Api._git_reason(out))


if __name__ == '__main__':
    unittest.main()
