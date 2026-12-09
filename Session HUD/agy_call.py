"""AMC's two agy calls, on Windows run in a process on a desktop of their own that is never
shown, so no window anything in them opens can flash up on the screen (issue #6).

    python agy_call.py models|usage <out.json>

writes {"result": ...} to out.json: the model ids (amc_core.agy_models) or the weekly limits
(amc_web.agy_usage). AMC starts it with run(), which waits for it and reads the file.

Why a desktop: a hidden console (CREATE_NEW_CONSOLE, SW_HIDE, e616c05) did not stop the
window, so it is something agy itself starts with a console of its own, shown, which AMC's
flags cannot reach. A process's children open their windows on its desktop unless told
otherwise, and this desktop (CreateDesktop) is not the one on the screen.
"""
import json
import os
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DESKTOP = 'AMC-agy'
_desk = None      # the desktop's handle, kept open: it lasts while a handle to it is open


def _desktop():
    """Makes the hidden desktop once; its name, or None when it could not be made."""
    global _desk
    if _desk:
        return DESKTOP
    import ctypes
    from ctypes import wintypes
    user32 = ctypes.WinDLL('user32', use_last_error=True)
    user32.CreateDesktopW.restype = wintypes.HANDLE
    user32.CreateDesktopW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR, ctypes.c_void_p,
                                      wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p]
    _desk = user32.CreateDesktopW(DESKTOP, None, None, 0, 0x10000000, None)   # GENERIC_ALL
    return DESKTOP if _desk else None


def _start(argv, desktop):
    """CreateProcess on `desktop`: the process handle, or None. subprocess cannot name a
    desktop (STARTUPINFO's lpDesktop), hence ctypes."""
    import ctypes
    from ctypes import wintypes

    class STARTUPINFOW(ctypes.Structure):
        _fields_ = [('cb', wintypes.DWORD), ('lpReserved', wintypes.LPWSTR), ('lpDesktop', wintypes.LPWSTR),
                    ('lpTitle', wintypes.LPWSTR), ('dwX', wintypes.DWORD), ('dwY', wintypes.DWORD),
                    ('dwXSize', wintypes.DWORD), ('dwYSize', wintypes.DWORD), ('dwXCountChars', wintypes.DWORD),
                    ('dwYCountChars', wintypes.DWORD), ('dwFillAttribute', wintypes.DWORD),
                    ('dwFlags', wintypes.DWORD), ('wShowWindow', wintypes.WORD), ('cbReserved2', wintypes.WORD),
                    ('lpReserved2', ctypes.c_void_p), ('hStdInput', wintypes.HANDLE),
                    ('hStdOutput', wintypes.HANDLE), ('hStdError', wintypes.HANDLE)]

    class PROCESS_INFORMATION(ctypes.Structure):
        _fields_ = [('hProcess', wintypes.HANDLE), ('hThread', wintypes.HANDLE),
                    ('dwProcessId', wintypes.DWORD), ('dwThreadId', wintypes.DWORD)]

    kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel32.CreateProcessW.argtypes = [wintypes.LPCWSTR, wintypes.LPWSTR, ctypes.c_void_p, ctypes.c_void_p,
                                        wintypes.BOOL, wintypes.DWORD, ctypes.c_void_p, wintypes.LPCWSTR,
                                        ctypes.POINTER(STARTUPINFOW), ctypes.POINTER(PROCESS_INFORMATION)]
    si = STARTUPINFOW()
    si.cb = ctypes.sizeof(si)
    si.lpDesktop = desktop
    pi = PROCESS_INFORMATION()
    line = ctypes.create_unicode_buffer(subprocess.list2cmdline(argv))
    if not kernel32.CreateProcessW(None, line, None, None, False, 0x00000010,   # CREATE_NEW_CONSOLE
                                   None, HERE, ctypes.byref(si), ctypes.byref(pi)):
        return None
    kernel32.CloseHandle(pi.hThread)
    return pi.hProcess


def run(what, timeout=90):
    """AMC's side: agy_call.py `what` on the hidden desktop, waited for. (result, True), or
    (None, False) when it could not be run that way (then AMC calls agy itself, as before)."""
    desktop = _desktop()
    if not desktop:
        return None, False
    import ctypes
    kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
    fd, out = tempfile.mkstemp(prefix='amc-agy-', suffix='.json')
    os.close(fd)
    try:
        argv = [sys.executable, os.path.join(HERE, 'agy_call.py'), what, out]
        # Through conhost.exe: a console started the usual way is handed, on Windows 11, to
        # Windows Terminal (the default terminal), which COM starts on the screen, not on this
        # desktop; conhost.exe named itself keeps the console its own (seen on a Windows 11
        # PC: the usual way showed on the screen, through conhost.exe nothing did).
        conhost = os.path.join(os.environ.get('SystemRoot', r'C:\Windows'), 'System32', 'conhost.exe')
        proc = _start(([conhost] if os.path.exists(conhost) else []) + argv, desktop)
        if not proc:
            return None, False
        try:
            if kernel32.WaitForSingleObject(proc, int(timeout * 1000)) != 0:   # not WAIT_OBJECT_0
                kernel32.TerminateProcess(proc, 1)
                return None, True
        finally:
            kernel32.CloseHandle(proc)
        try:
            with open(out, encoding='utf-8') as f:
                return json.load(f).get('result'), True
        except (OSError, ValueError):
            return None, True
    finally:
        try:
            os.remove(out)
        except OSError:
            pass


def main():
    what, out = sys.argv[1], sys.argv[2]
    if what == 'models':
        import amc_core
        result = amc_core.agy_models()
    else:
        import importlib
        result = importlib.import_module('amc_web').agy_usage()
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({'result': result, 'at': time.time()}, f)


if __name__ == '__main__':
    main()
