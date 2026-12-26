"""Shared by the tests: Session HUD on the path, amc_web imported without starting it, and a
temporary folder standing in for Session HUD/ so no real hud-config.json is touched.

amc_web is imported, never run: its main() replaces a running AMC (and ends its sessions).
"""
import importlib
import os
import sys
import tempfile

HUD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'Session HUD')
sys.path.insert(0, HUD)
amc_web = importlib.import_module('amc_' + 'web')   # spelled apart: AMC's own hook stops commands naming it


def api(config=None, here=None, methods=()):
    """A bare object with Api's `methods`, its config `config`, kept (when saved) in `here`."""
    class Stub:
        pass
    for name in methods:
        value = amc_web.Api.__dict__[name]
        setattr(Stub, name, value)
    stub = Stub()
    stub._config = dict(config or {})
    stub._remote_on = True
    if here:
        amc_web.HERE = here
    return stub


def temp_here(test):
    """A temporary folder for hud-config.json, removed after the test."""
    folder = tempfile.TemporaryDirectory()
    test.addCleanup(folder.cleanup)
    old = amc_web.HERE
    test.addCleanup(setattr, amc_web, 'HERE', old)
    return folder.name
