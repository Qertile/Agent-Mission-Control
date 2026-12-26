#!/usr/bin/env python3
"""Agent Mission Control: one window for everything. The Agents Launcher starts it.

Left, the task list; middle, account usage and the live Claude Code sessions (and
this window's Codex and Antigravity tabs) with a 60-second activity sparkline each; right, a terminal
tab per agents.json session, drawn by xterm.js. Each tab is a pseudo-terminal this
process owns - ptyprocess on Linux, ConPTY (pywinpty) on Windows - running `claude` on
the session's fixed id, `codex` for an entry with "tool": "codex" or `agy` for one with
"tool": "agy", so closing the window ends them; their conversations are kept and resume next time.

    python3 amc_web.py                    the agents.json tabs ticked "Open on start"
    python3 amc_web.py --agents FILE      another agents.json, e.g. for testing
    python3 amc_web.py --shell            tabs run the login shell instead of claude

Needs: pywebview (Linux: sudo apt install python3-webview; Windows: pip install
pywebview pywinpty), and openpyxl for the task statuses.
"""

import base64
import http.client
import json
import os
import random
import re
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from collections import deque
from datetime import date, datetime, timedelta

import webview
from webview.dom import DOMEventHandler

import agy_call
import amc_groups
import amc_core as core
import bt_link
import discuss
import remote
from amc_core import (HERE, TASK_DIR, TASKS_PATH, XLSX_PATH, TASKS_SCRIPT, LAUNCHER_DIR, WORK_DIR,
                      CREATE_ON_SEND, load_json, active_sessions, transcript_path, account_usage,
                      format_tokens, format_remaining, format_uptime)

sys.path.insert(0, TASK_DIR)
import tasks  # noqa: E402

WINDOWS = os.name == 'nt'
if WINDOWS:
    from winpty import PtyProcess
else:
    from ptyprocess import PtyProcessUnicode as PtyProcess

ACTIVITY_WINDOW = 60
# The page's theme variables, so the status colors follow the theme.
STATUS_COLORS = {'busy': 'var(--busy)', 'running': 'var(--busy)', 'waiting': 'var(--wait)', 'idle': 'var(--idle)',
                 'hibernating': 'var(--sleep)'}
# A tab's session idle this long (no turn running, nothing typed) has its process ended to
# free its memory (about 150 MB); a click on the tab starts it again, in the same conversation.
HIBERNATE_AFTER = 30 * 60
SLIDES = 'user-background-slides'             # web/ folder of the background slide show's picture
PICTURES = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.bmp'}
INBOX = os.path.join(HERE, 'inbox')         # messages from amc_send.py (_inbox_loop)
GREY = 'var(--grey)'
HISTORY = 400_000                          # characters of each tab's output kept for the phone page
# The aliases `claude --model` takes for the latest model of each family; '' is Claude Code's default.
# Codex's list comes from its models cache (amc_core.codex_models), Antigravity's from `agy models`.
MODELS = ['fable', 'opus', 'sonnet', 'haiku']
FEEDBACK_URL = 'https://github.com/Qertile/Agent-Mission-Control/issues/new'   # ⚙ → Send feedback
RUNS_WHEN_OPENED = ('.exe', '.bat', '.cmd', '.com', '.msi', '.ps1', '.vbs', '.vbe', '.js', '.jse', '.wsf', '.wsh', '.scr',
                    '.lnk', '.url', '.hta', '.reg', '.sh', '.desktop', '.appimage', '.run', '.py', '.pyw', '.jar', '.app')
APP_ID = 'AgentMissionControl'             # Windows taskbar identity (main(), _set_relaunch)
REPO_URL = 'https://github.com/Qertile/Agent-Mission-Control.git'   # ⚙ → Update from GitHub
LOG = os.path.join(HERE, 'amc-web.log')            # the launchers send this process's errors here
try:
    LOG_START = os.path.getsize(LOG)               # where this run's part of it begins (Linux appends)
except OSError:
    LOG_START = 0
UPDATE_NOTE = os.path.join(HERE, 'update-note.json')   # what an Update brought, until the restart shows it
HANDOFF_MESSAGES = 50                      # of a conversation, for the tool it moves to
HANDOFF_DIR = os.path.join(LAUNCHER_DIR, 'handoff')
PIN_MAX = 20_000                           # characters kept of one pinned message
AGY_TURNS_PER_HOUR = 6                     # Relax mode's level for Antigravity, which has no readable turns
# Codex makes a tab's thread as the tab starts (session_meta's time) but writes the
# rollout only at the first message, so a new tab's thread is the new rollout in
# WORK_DIR whose thread started this close after the tab.
THREAD_MATCH = (timedelta(seconds=-2), timedelta(seconds=30))


def pins_path():
    return os.path.join(os.path.dirname(core.AGENTS_PATH), 'pins.json')


def typed_message(line, tool):
    """Whether a transcript line (bytes) is a message typed into the session, told by its
    text alone, without parsing: for Claude a user line that is not a tool's result, a note
    of Claude Code's own (isMeta, a <command>) or a subagent's; for Codex a user_message."""
    if tool == 'codex':
        return b'"type":"user_message"' in line
    return (b'"type":"user"' in line and b'"tool_result"' not in line and b'"isMeta":true' not in line
            and b'"isSidechain":true' not in line and b'"isCompactSummary":true' not in line
            and b'"content":"<' not in line and b'"text":"<' not in line)


def arg_value(flag):
    if flag in sys.argv[:-1]:
        return sys.argv[sys.argv.index(flag) + 1]
    return None


def window_caption(minutes):
    """A limit window's length as the pies name it: 5H, WEEK, otherwise days or hours."""
    named = {300: '5H', 10080: 'WEEK'}
    if minutes in named:
        return named[minutes]
    return f'{minutes // 1440}D' if minutes % 1440 == 0 else f'{minutes // 60}H'


def limit_row(caption, used, reset):
    """A Codex or agy limit as the usage panel shows it: the percentage used on the
    label's line, its reset under it (as Claude's are)."""
    note = ''
    if reset:
        note = f"resets {reset:%a %m-%d %H:%M} · {format_remaining((reset - datetime.now()).total_seconds())} left"
    return {'caption': caption, 'used': f'{used:.0f}% used', 'note': note, 'frac': used / 100}


def first_prompt(name):
    """Agents Launcher/prompts/<name>.md, or None."""
    try:
        with open(os.path.join(LAUNCHER_DIR, 'prompts', f'{name}.md'), encoding='utf-8') as f:
            return f.read()
    except OSError:
        return None


def refresh_path():
    """Adds to this process's PATH what an installer added since it started: Windows'
    saved PATH (machine, then user), and on both the installers' ~/.local/bin."""
    parts = os.environ.get('PATH', '').split(os.pathsep)
    new = []
    if WINDOWS:
        import winreg
        for root, key in ((winreg.HKEY_LOCAL_MACHINE, r'SYSTEM\CurrentControlSet\Control\Session Manager\Environment'),
                          (winreg.HKEY_CURRENT_USER, 'Environment')):
            try:
                with winreg.OpenKey(root, key) as k:
                    new += os.path.expandvars(winreg.QueryValueEx(k, 'Path')[0]).split(os.pathsep)
            except OSError:
                pass
    new.append(os.path.join(os.path.expanduser('~'), '.local', 'bin'))
    add = [d for d in new if d and d not in parts and os.path.isdir(d)]
    if add:
        os.environ['PATH'] = os.pathsep.join(parts + add)


def is_codex(entry):
    return (entry or {}).get('tool') == 'codex'


def codex_thread(entry):
    """The entry's Codex thread when its rollout is still there, otherwise ''."""
    thread = entry.get('thread') or ''
    return thread if thread and core.codex_rollout(thread) else ''


def headless(pid):
    """True for a process with no terminal, such as a scheduled `claude -p` job: there
    is no window to find it in. Linux only (the tty field of /proc/<pid>/stat)."""
    if WINDOWS:
        return False
    try:
        with open(f'/proc/{int(pid)}/stat') as f:
            stat = f.read()
        return int(stat[stat.rindex(')') + 2:].split()[4]) == 0
    except (OSError, ValueError, IndexError):
        return False


def is_agy(entry):
    return (entry or {}).get('tool') == 'agy'


def agy_conversation(entry):
    """The entry's Antigravity conversation when its file is still there, otherwise ''."""
    cid = entry.get('conversation') or ''
    return cid if core.agy_conversation(cid) else ''


def agy_usage():
    """agy's weekly limits (amc_core.parse_agy_usage), read the way a person would: a
    hidden `agy` in WORK_DIR, typed /usage, its screen read, then closed. It only looks
    the limits up, so no model quota is spent and no conversation is made. None when
    agy is missing, asks something first (such as trusting the folder) or shows no limits."""
    exe = shutil.which('agy')
    if not exe:
        return None
    env = dict(os.environ)
    if not WINDOWS:
        env.update(TERM='xterm-256color')
    own_console()
    proc = PtyProcess.spawn([exe], cwd=WORK_DIR, env=env, dimensions=(50, 140))
    # When AMC runs agy, to match a window seen on screen to it (issue #6).
    print(f'{datetime.now():%Y-%m-%d %H:%M:%S.%f} agy usage read: agy pid {proc.pid}', file=sys.stderr, flush=True)
    out = []

    def pump():
        while True:
            try:
                out.append(proc.read(65536))
            except (EOFError, OSError):
                return
    threading.Thread(target=pump, daemon=True).start()
    plain = lambda start=0: re.sub(r'\x1b\[[0-9;?<>=]*[a-zA-Z~]|\x1b[()][0-9A-Z]|\x1b\][^\x07]*\x07', '',
                                   ''.join(out[start:]))

    def wait(done, seconds):
        end = time.time() + seconds
        while time.time() < end:
            if done():
                return True
            time.sleep(0.3)
        return False
    try:
        if not wait(lambda: 'for shortcuts' in plain() or 'trust' in plain(), 30) or 'trust' in plain():
            return None
        proc.write('\x1b')                 # a notice over the prompt, if any
        time.sleep(1)
        mark = len(out)
        proc.write('/usage')
        time.sleep(1.5)
        proc.write('\r')
        # Every group's limit is drawn once each has its reset line.
        wait(lambda: 0 < plain(mark).count('Weekly Limit') <=
             plain(mark).count('Refreshes in') + plain(mark).count('Quota available'), 20)
        time.sleep(0.5)
        screen = plain(mark)
        return core.parse_agy_usage(screen[screen.rfind('Models & Quota'):])
    finally:
        # Windows: close, not only terminate. terminate leaves pywinpty's socket pair open, so
        # its reader thread and pump() above keep the pty, and with it the console host (one
        # conhost.exe per call), alive; close() ends both. Linux: terminate only, as
        # ptyprocess's close() waits for pump()'s read to give up its lock, which it never does.
        try:
            if WINDOWS:
                proc.close(force=True)
            else:
                proc.terminate(force=True)
        except Exception:
            pass
        if WINDOWS:
            free_pty(proc)
        print(f'{datetime.now():%Y-%m-%d %H:%M:%S.%f} agy usage read: ended', file=sys.stderr, flush=True)


def agy_hidden(what):
    """AMC's agy calls: `agy models` (amc_core.agy_models) or the usage read (agy_usage). On
    Windows in agy_call.py on a desktop that is never shown, so no window agy opens flashes up
    (issue #6); here, or when that cannot be done, in this process as before."""
    if WINDOWS:
        stamp = lambda s: print(f'{datetime.now():%Y-%m-%d %H:%M:%S.%f} agy {what} on the hidden desktop: {s}',
                                file=sys.stderr, flush=True)
        stamp('started')
        result, ran = agy_call.run(what, 60 if what == 'models' else 120)
        stamp('ended' if ran else 'could not, so here')
        if ran:
            return result or ([] if what == 'models' else None)
    return core.agy_models() if what == 'models' else agy_usage()


def processes():
    """{pid: (parent pid, start time as a Unix time)} of every process, or {} when they
    cannot be read."""
    procs = {}
    if WINDOWS:
        import ctypes
        from ctypes import wintypes

        class Entry(ctypes.Structure):
            _fields_ = [('dwSize', wintypes.DWORD), ('cntUsage', wintypes.DWORD),
                        ('th32ProcessID', wintypes.DWORD), ('th32DefaultHeapID', ctypes.c_size_t),
                        ('th32ModuleID', wintypes.DWORD), ('cntThreads', wintypes.DWORD),
                        ('th32ParentProcessID', wintypes.DWORD), ('pcPriClassBase', ctypes.c_long),
                        ('dwFlags', wintypes.DWORD), ('szExeFile', ctypes.c_wchar * 260)]
        k32 = ctypes.WinDLL('kernel32', use_last_error=True)
        k32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
        k32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
        k32.Process32FirstW.argtypes = k32.Process32NextW.argtypes = [wintypes.HANDLE, ctypes.POINTER(Entry)]
        k32.OpenProcess.restype = wintypes.HANDLE
        k32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
        k32.GetProcessTimes.argtypes = [wintypes.HANDLE] + [ctypes.POINTER(wintypes.FILETIME)] * 4
        k32.CloseHandle.argtypes = [wintypes.HANDLE]
        snap = k32.CreateToolhelp32Snapshot(2, 0)            # TH32CS_SNAPPROCESS
        if not snap or snap == wintypes.HANDLE(-1).value:
            return {}
        try:
            e = Entry()
            e.dwSize = ctypes.sizeof(Entry)
            ok = k32.Process32FirstW(snap, ctypes.byref(e))
            while ok:
                start = 0.0
                h = k32.OpenProcess(0x1000, False, e.th32ProcessID)   # PROCESS_QUERY_LIMITED_INFORMATION
                if h:
                    times = [wintypes.FILETIME() for _ in range(4)]
                    if k32.GetProcessTimes(h, *[ctypes.byref(t) for t in times]):
                        ft = times[0].dwHighDateTime << 32 | times[0].dwLowDateTime
                        start = ft / 1e7 - 11644473600
                    k32.CloseHandle(h)
                procs[e.th32ProcessID] = (e.th32ParentProcessID, start)
                ok = k32.Process32NextW(snap, ctypes.byref(e))
        finally:
            k32.CloseHandle(snap)
        return procs
    try:
        boot = next(float(line.split()[1]) for line in open('/proc/stat') if line.startswith('btime'))
        tick = os.sysconf('SC_CLK_TCK')
    except (OSError, StopIteration, ValueError):
        return {}
    for name in os.listdir('/proc'):
        if not name.isdigit():
            continue
        try:
            with open(f'/proc/{name}/stat') as f:
                fields = f.read().rsplit(')', 1)[1].split()
            procs[int(name)] = (int(fields[1]), boot + int(fields[19]) / tick)
        except (OSError, IndexError, ValueError):
            pass
    return procs


def shuffled(names, seed, turn):
    """`names` in the random order of round `turn`; a round never starts with the picture the
    one before it ended with. One or two pictures have no order worth shuffling."""
    if len(names) < 3:
        return names
    def order(k):
        out = list(names)
        random.Random(f'{seed}-{k}').shuffle(out)
        return out
    now = order(turn)
    if now[0] == order(turn - 1)[-1]:      # swapping the first two leaves every round's last as it is
        now[0], now[1] = now[1], now[0]
    return now


def started_since(pid, since):
    """True when a process under `pid` (its child, their children...) started after `since`:
    a command the session left running in the background. Those there from its start (a
    launcher's node, an MCP server) are not counted."""
    procs = processes()
    children = {}
    for p, (parent, start) in procs.items():
        if p != parent:
            children.setdefault(parent, []).append(p)
    todo, seen = list(children.get(pid, [])), set()
    while todo:
        p = todo.pop()
        if p in seen:
            continue
        seen.add(p)
        if procs[p][1] > since:
            return True
        todo += children.get(p, [])
    return False


def own_console():
    """Windows: give AMC (pythonw.exe, which has no console) a hidden console of its own,
    kept for its life. pywinpty's ConPTY makes one with AllocConsole() whenever the process
    has none and frees it with FreeConsole() when that pty closes, but the console host
    (conhost.exe) stays, and its window shows for a moment before being hidden. A usage read
    that got the first console so left one conhost.exe behind per read (issue #6). With a
    console already here, pywinpty's AllocConsole() fails and it neither makes nor frees one.
    Called before each pty, in case something freed it."""
    if not WINDOWS:
        return
    import ctypes
    kernel32 = ctypes.windll.kernel32
    if kernel32.GetConsoleWindow():
        return
    if kernel32.AllocConsole():
        window = kernel32.GetConsoleWindow()
        if window:
            ctypes.windll.user32.ShowWindow(window, 0)       # SW_HIDE


def free_pty(proc, seconds=5):
    """Windows: let a closed PtyProcess's pty, and with it its console host, go. pywinpty's
    own reader thread holds the pty, and its read waits for output that never comes once
    the program is gone, so the pty and its conhost.exe stayed (one per agy usage read,
    about 143 a day). close() cancels that read only once, and can miss it; cancelling
    until the thread ends lets the pty be freed with proc."""
    thread = getattr(proc, '_thread', None)
    end = time.time() + seconds
    while thread is not None and thread.is_alive() and time.time() < end:
        try:
            proc.pty.cancel_io()
        except Exception:
            return
        time.sleep(0.1)


def agent_argv(entry):
    """The command a tab runs for the agents.json entry. First run creates the
    session with its fixed id and, when
    Agents Launcher/prompts/<name>.md exists, sends that file as its first message;
    later runs resume the same conversation. An entry with "fork_of" (Fork…) starts
    instead as a copy of that session's conversation (--fork-session). --name pins the name in the registry, and
    the entry's "model", when set, is passed as --model.

    A Codex entry cannot choose its id: a new one starts plain `codex` (with the prompt
    file as its first message) and its "thread" is filled in once Codex has made one;
    from then on it runs `codex resume <thread>`. Its model is passed as -m.

    An Antigravity entry works the same way: plain `agy` (the prompt file through -i)
    until its "conversation" is found, then `agy --conversation <id>`; model as --model."""
    if '--shell' in sys.argv:
        return [os.environ.get('COMSPEC', 'cmd.exe') if WINDOWS else os.environ.get('SHELL', '/bin/bash')]
    sid, name = entry['id'], entry['name']
    prompt = first_prompt(name)
    if prompt and entry.get('handoff'):
        # Moved from another tool by ⚙ → Default AI: that conversation's end, to read first.
        prompt += (f"\n\n開始前先讀 `{entry['handoff']}`：那是你接手前，這個 session 用 "
                   f"{discuss.LABELS.get(entry.get('handoff_from'), '')} 時最近 {HANDOFF_MESSAGES} 則對話，"
                   "照著接續，不要重做已經做完的事。")
    if is_codex(entry):
        argv = [shutil.which('codex') or 'codex']
        model = ['-m', entry['model']] if entry.get('model') else []
        thread = codex_thread(entry)
        if thread:
            return argv + ['resume', thread] + model
        if entry.get('fork_of'):
            # A fork's first run: a new thread from the "fork_of" thread's conversation so far.
            return argv + ['fork', entry['fork_of']] + model
        return argv + model + ([prompt] if prompt else [])
    if is_agy(entry):
        argv = [shutil.which('agy') or 'agy']
        model = ['--model', entry['model']] if entry.get('model') else []
        cid = agy_conversation(entry)
        if cid:
            return argv + ['--conversation', cid] + model
        return argv + model + (['-i', prompt] if prompt else [])
    argv = [shutil.which('claude') or 'claude']
    model = ['--model', entry['model']] if entry.get('model') else []
    if transcript_path(sid):
        return argv + ['--resume', sid, '--name', name] + model
    if entry.get('fork_of'):
        # A fork's first run: the "fork_of" session's conversation so far, under this id.
        return argv + ['--resume', entry['fork_of'], '--fork-session', '--session-id', sid, '--name', name] + model
    argv += ['--session-id', sid, '--name', name] + model
    if prompt is not None:
        argv.append(prompt)
    return argv


class Term:
    """One pseudo-terminal and the thread reading it."""

    def __init__(self, tid, argv, on_output, on_exit):
        env = dict(os.environ)
        if not WINDOWS:
            env.update(TERM='xterm-256color', COLORTERM='truecolor')
        own_console()
        self.proc = PtyProcess.spawn(argv, cwd=WORK_DIR, env=env, dimensions=(30, 100))
        self.lock = threading.Lock()
        self.started = datetime.now()
        self.typed = time.time()           # when something was last typed in
        self.enters = deque(maxlen=20)     # when Enter was typed: tells apart Codex/agy tabs started together
        self.before = set()                # agy: the conversations there when it started
        self.size = (100, 30)              # cols, rows: the phone page draws at the same size
        threading.Thread(target=self.pump, args=(tid, on_output, on_exit), daemon=True).start()

    def pump(self, tid, on_output, on_exit):
        while True:
            try:
                data = self.proc.read(65536)
            except (EOFError, OSError):
                break
            if data:
                on_output(tid, data)
        on_exit(tid, self)

    def write(self, data):
        self.typed = time.time()
        if '\r' in data:
            self.enters.append(datetime.now())
        with self.lock:
            self.proc.write(data)

    def resize(self, cols, rows):
        self.proc.setwinsize(rows, cols)
        self.size = (cols, rows)

    def alive(self):
        try:
            return self.proc.isalive()
        except Exception:
            return False

    def close(self):
        # Windows: close and free the pty, or its conhost.exe stays (see agy_usage).
        try:
            if WINDOWS:
                self.proc.close(force=True)
            elif self.proc.isalive():
                self.proc.terminate(force=True)
        except Exception:
            pass
        if WINDOWS:
            free_pty(self.proc)


class Api:
    """Called from the page as window.pywebview.api.<name>(...). Private members start
    with "_": pywebview hands every public attribute to the page."""

    def __init__(self):
        self._window = None
        self._drop_hooked = False
        self._terms = {}                   # agents.json id -> Term while its process runs
        self._extra = {}                   # a tab not in agents.json (⚙ → Accounts) -> its tool and name
        self._out = {}                     # id -> output not yet handed to the page
        self._out_lock = threading.Lock()
        self._hist = {}                    # id -> {'buf': the latest output, 'end': chars ever written}
        self._mirror = deque(maxlen=300)   # (n, code): what _js ran, for the remote desktop page
        self._mirror_n = 0
        self._started = False
        self._start_lock = threading.Lock()
        self._config = load_json(os.path.join(HERE, 'hud-config.json')) or {}
        self._usage = {'snap': None, 'fetched': None, 'failed': False, 'week': None, 'week_at': None,
                       'account': None, 'account_at': None, 'account_error': None, 'codex': None,
                       'agy': None, 'agy_at': None}
        self._samples, self._transcripts, self._last_len = {}, {}, {}
        self._turns = {}                   # transcript path -> (bytes read, turns counted)
        self._ended_turns = {}             # an ended session's id -> its turns, counted once
        self._sessions = []
        self._asleep = set()               # the tabs hibernating: process ended after HIBERNATE_AFTER idle
        self._idle_since = {}              # id -> when its session was first seen idle, this time
        self._codex_models = []
        self._disc_tabs = set()            # the discussions with a tab open on the page
        self._agy_models, self._agy_models_at = [], None
        self._metas = {}                   # rollout path -> its session_meta, read once
        self._seen = {}                    # rollout path -> when this window first saw it
        self._pins_lock = threading.Lock()

    # --- pinned messages: each session's, in pins.json next to agents.json, the same on
    # the desktop, the remote desktop and the phone page

    def pins(self):
        """{session id: [{'id', 'text', 'at'}]}, oldest first."""
        return load_json(pins_path()) or {}

    def pin(self, sid, text):
        text = str(text).strip()[:PIN_MAX]
        if text:
            self._edit_pins(sid, lambda ps: ps + [{'id': uuid.uuid4().hex[:8], 'text': text,
                                                   'at': datetime.now().strftime('%Y-%m-%d %H:%M')}])

    def unpin(self, sid, pin_id):
        self._edit_pins(sid, lambda ps: [p for p in ps if p['id'] != pin_id])

    def _edit_pins(self, sid, change):
        with self._pins_lock:
            all_pins = self.pins()
            ps = change(all_pins.get(sid) or [])
            if ps:
                all_pins[sid] = ps
            else:
                all_pins.pop(sid, None)
            path = pins_path()
            with open(path + '.tmp', 'w', encoding='utf-8') as f:
                json.dump(all_pins, f, ensure_ascii=False, indent=1)
            os.replace(path + '.tmp', path)
        self._js(f'amc.setPins({json.dumps(sid)}, {json.dumps(ps)})')

    # --- page -> python: tabs and terminals

    def init(self):
        """Starts the background work and the ticked tabs; returns the tab list. Only the
        first call does: the remote desktop page (remote.py) calls it too."""
        if self._started:
            return self.tabs()
        self._started = True
        threading.Thread(target=self._flush_loop, daemon=True).start()
        threading.Thread(target=self._usage_loop, daemon=True).start()
        threading.Thread(target=self._activity_loop, daemon=True).start()
        threading.Thread(target=self._agy_usage_loop, daemon=True).start()
        threading.Thread(target=self._hibernate_loop, daemon=True).start()
        self._bt_listen()
        threading.Thread(target=self._inbox_loop, daemon=True).start()
        remote.start(self, self._config.get('remote'), os.path.join(HERE, 'web'))
        self._remote_on = bool((self._config.get('remote') or {}).get('token'))
        if self.groups.all() and '--shell' not in sys.argv:
            self.groups.start()
        running = {s['sid'] for s in active_sessions()}
        for e in core.agents():
            # A session already running elsewhere (another terminal) is left there.
            if e.get('autoOpen', True) and e['id'] not in running:
                # One that cannot start (its tool not installed) must not stop the rest.
                try:
                    self._start(e)
                except Exception as err:
                    self._output(e['id'], f'\x1b[31mcould not start: {err}\x1b[0m\r\n')
        return self.tabs()

    def tabs(self):
        return ([{'id': e['id'], 'name': e['name'], 'tool': e.get('tool') or 'claude', 'running': e['id'] in self._terms,
                  'asleep': e['id'] in self._asleep}
                 for e in core.agents()] +
                [{'id': tid, 'name': x['name'], 'tool': x['tool'], 'running': True}
                 for tid, x in list(self._extra.items()) if tid in self._terms])

    def open_tab(self, tid):
        """Starts the tab's process when it is not running. Returns None or what went wrong."""
        if tid in self._terms:
            return None
        if tid in {s['sid'] for s in active_sessions()}:
            return 'already running outside this window'
        entry = next((e for e in core.agents() if e['id'] == tid), None)
        if not entry:
            return 'not in agents.json'
        try:
            self._start(entry)
        except Exception as e:
            return str(e)
        return None

    def new_session(self, name, tool='claude', replace=False):
        """Adds a session named `name` with a new id to agents.json and starts its tab;
        tool 'codex' makes it a Codex session, 'agy' an Antigravity one. A name already there
        answers {'exists': True, 'error': ...}; replace=True then takes that one's place.
        Returns {'id': ...} or {'error': ...}."""
        name = ' '.join(str(name).split())
        if not name:
            return {'error': 'type a name'}
        if any(e['name'] == name for e in core.agents()) and not replace:
            return {'exists': True, 'error': f"'{name}' already exists"}
        entry = {'name': name, 'id': str(uuid.uuid4()), 'window': 1}
        if tool == 'codex':
            if not shutil.which('codex') and '--shell' not in sys.argv:
                return {'error': 'codex is not on PATH'}
            entry['tool'] = 'codex'
        elif tool == 'agy':
            if not shutil.which('agy') and '--shell' not in sys.argv:
                return {'error': 'agy is not on PATH'}
            entry['tool'] = 'agy'
        elif not shutil.which('claude') and '--shell' not in sys.argv:
            return {'error': 'claude is not on PATH'}
        self._add_entry(entry)
        try:
            self._start(entry)
        except Exception as e:
            return {'error': str(e)}
        return {'id': entry['id']}

    def default_tool(self):
        """⚙ → Default AI: the tool Task Reminder and Session Manager are made with on their
        first send. {'tool': 'claude' | 'codex' | 'agy', 'installed': [...]}. hud-config.json's
        "defaultTool" when installed, otherwise Claude Code, Codex, Antigravity, the first
        installed. `made`: those two already in agents.json, with their tool and busy or not."""
        installed = [t for t in ('claude', 'codex', 'agy') if shutil.which(t)]
        chosen = self._config.get('defaultTool')
        tool = chosen if chosen in installed else (installed or ['claude'])[0]
        busy = {s['sid'] for s in self._sessions if s.get('status') == 'busy'}
        made = [{'name': e['name'], 'tool': e.get('tool') or 'claude', 'busy': e['id'] in busy}
                for e in core.agents() if e['name'] in CREATE_ON_SEND]
        return {'tool': tool, 'installed': installed, 'made': made, 'version': self._version(),
                'developer': bool(self._config.get('developerMode'))}

    def set_default_tool(self, tool, move=False):
        """Keeps `tool` as "defaultTool" in hud-config.json, the rest of the file as it was.
        move: Task Reminder and Session Manager on another tool move to this one too: each
        gets a new entry in its place (new id, no model), with its last HANDOFF_MESSAGES
        messages in handoff/<name>.md to read first (none from Antigravity, which cannot be
        read), and starts again if it was running. The old conversation stays in its tool."""
        if tool not in ('claude', 'codex', 'agy'):
            return
        path = os.path.join(HERE, 'hud-config.json')
        config = load_json(path) or {}
        config['defaultTool'] = tool
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
            f.write('\n')
        os.replace(path + '.tmp', path)
        self._config['defaultTool'] = tool
        if move:
            self._move_to(tool)

    def _move_to(self, tool):
        sessions, restart = core.agents(), []
        for i, e in enumerate(sessions):
            if e['name'] not in CREATE_ON_SEND or (e.get('tool') or 'claude') == tool:
                continue
            new = {k: v for k, v in e.items() if k in ('name', 'window', 'autoOpen')}
            new['id'] = str(uuid.uuid4())
            if tool != 'claude':
                new['tool'] = tool
            handoff = self._handoff(e)
            if handoff:
                new.update(handoff=handoff, handoff_from=e.get('tool') or 'claude')
            sessions[i] = new
            term = self._terms.get(e['id'])
            if term:
                term.close()
                restart.append(new)
        core.save_agents(sessions)
        for new in restart:
            try:
                self._start(new)
            except Exception:
                pass
        self._js('amc.syncTabs()')

    def _handoff(self, entry):
        """Writes the entry's last HANDOFF_MESSAGES messages to handoff/<name>.md; returns
        its path, or '' when there are none (Antigravity's conversations cannot be read)."""
        if is_agy(entry):
            return ''
        if is_codex(entry):
            thread = codex_thread(entry)
            path, parse, label = core.codex_rollout(thread) if thread else '', remote.codex_message, 'Codex'
        else:
            path, parse, label = core.transcript_path(entry['id']), remote.claude_message, 'Claude'
        msgs = remote.chat(path, parse)[-HANDOFF_MESSAGES:] if path else []
        if not msgs:
            return ''
        os.makedirs(HANDOFF_DIR, exist_ok=True)
        out = os.path.join(HANDOFF_DIR, f"{entry['name']}.md")
        with open(out, 'w', encoding='utf-8') as f:
            f.write(f"# {entry['name']}：用 {label} 時最近 {len(msgs)} 則對話\n\n")
            for m in msgs:
                f.write(f"**{'使用者' if m['who'] == 'user' else label}：**\n\n{m['text']}\n\n---\n\n")
        return out

    def _version(self):
        """This copy's version for the foot of ⚙: `git describe --tags --long` (v3.5.1-3-g40c93e7:
        the latest tag, the commits after it, g + the commit); without git, the newest "– vX"
        heading of CHANGELOG.md."""
        if getattr(self, '_ver', None) is None:
            self._ver = ''
            try:
                if self._git() and os.path.isdir(os.path.join(core.ROOT, '.git')):
                    # --long: the commit too when it is the tagged one (v3.5.2-0-g8a62666).
                    self._ver = self._run_git('describe', '--tags', '--long').stdout.strip()
                if not self._ver:
                    with open(os.path.join(core.ROOT, 'CHANGELOG.md'), encoding='utf-8') as f:
                        m = re.search(r'^## .*? – (v[\d.]+):', f.read(), re.M)
                    self._ver = m[1] if m else ''
            except Exception:
                pass
        return self._ver

    @staticmethod
    def _git():
        """The git to run: the one on PATH, otherwise (Windows) the MinGit _install_git put in."""
        mingit = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Programs', 'MinGit', 'cmd', 'git.exe')
        return shutil.which('git') or (mingit if WINDOWS and os.path.isfile(mingit) else None)

    @staticmethod
    def _install_git():
        """Installs git for ⚙ → Update. Windows: the latest MinGit (Git for Windows' own
        zip, no installer, no admin) into %LOCALAPPDATA%\\Programs\\MinGit. Linux: apt with
        pkexec's password box. Returns None or what went wrong."""
        if WINDOWS:
            import urllib.request
            import zipfile
            try:
                api = 'https://api.github.com/repos/git-for-windows/git/releases/latest'
                with urllib.request.urlopen(api, timeout=30) as r:
                    assets = json.load(r)['assets']
                arch = 'arm64' if os.environ.get('PROCESSOR_ARCHITECTURE') == 'ARM64' else '64-bit'
                url = next(a['browser_download_url'] for a in assets
                           if re.fullmatch(rf'MinGit-[\d.]+-{arch}\.zip', a['name']))
                zpath = os.path.join(tempfile.gettempdir(), 'MinGit.zip')
                urllib.request.urlretrieve(url, zpath)
                with zipfile.ZipFile(zpath) as z:
                    z.extractall(os.path.join(os.environ['LOCALAPPDATA'], 'Programs', 'MinGit'))
                os.remove(zpath)
            except Exception as e:
                return f'could not install git: {e}'
            return None
        if not (shutil.which('pkexec') and shutil.which('apt-get')):
            return 'git is not installed: sudo apt install git'
        try:
            r = subprocess.run(['pkexec', 'apt-get', 'install', '-y', 'git'], capture_output=True,
                               text=True, timeout=600, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return 'installing git took over 10 minutes'
        return None if r.returncode == 0 else 'git was not installed: sudo apt install git'

    def accounts(self):
        """⚙ → Accounts: [{'tool', 'label', 'account'}] for the installed Claude Code and Codex,
        `account` what their own status command says (Claude's email). Antigravity has no
        command to log in or out, so it is not listed."""
        kw = {'creationflags': subprocess.CREATE_NO_WINDOW} if WINDOWS else {}
        def run(argv):
            try:
                r = subprocess.run(argv, capture_output=True, text=True, timeout=15,
                                   stdin=subprocess.DEVNULL, cwd=WORK_DIR, **kw)
                return (r.stdout + r.stderr).strip()   # codex says it on stderr
            except Exception:
                return ''
        out = []
        if shutil.which('claude'):
            try:
                text = run([shutil.which('claude'), 'auth', 'status', '--json'])
                st = json.loads(text[text.find('{'):text.rfind('}') + 1] or '{}')
            except ValueError:
                st = {}
            account = (st.get('email') or st.get('authMethod') or 'logged in') if st.get('loggedIn') else 'not logged in'
            out.append({'tool': 'claude', 'label': 'Claude', 'account': account})
        if shutil.which('codex'):
            first = (run([shutil.which('codex'), 'login', 'status']).splitlines() or ['not logged in'])[0]
            out.append({'tool': 'codex', 'label': 'Codex', 'account': first.replace('Logged in using ', '')})
        if shutil.which('agy'):
            # agy has no command that says which account it uses.
            out.append({'tool': 'agy', 'label': 'Agy', 'account': ''})
        return out

    def switch_account(self, tool):
        """Opens a tab that logs `tool` out and in again (its own commands, the browser for
        the new account), then waits for Enter and goes away. Every tab of that tool uses
        the new account from then on. Returns {'id': ...} or {'error': ...}."""
        cmds = {'claude': ['claude auth logout', 'claude auth login'], 'codex': ['codex logout', 'codex login']}
        if tool == 'agy' and shutil.which('agy'):
            # agy logs out and in only inside itself (/logout, /login): it opens with /logout
            # typed; /login is left to you, then quit agy (Ctrl+C) to close the tab.
            r = self._run_tab('login-agy', 'Agy login', 'agy', [], [shutil.which('agy')])
            if 'id' in r:
                term = self._terms.get('login-agy')
                def logout():
                    time.sleep(5)
                    if term and term.alive():
                        term.write('/logout')
                        time.sleep(0.5)
                        term.write('\r')
                threading.Thread(target=logout, daemon=True).start()
            return r
        if tool not in cmds or not shutil.which(tool):
            return {'error': f'{tool} is not installed'}
        return self._run_tab(f'login-{tool}', {'claude': 'Claude login', 'codex': 'Codex login'}[tool],
                             tool, cmds[tool])

    def install_tool(self, tool):
        """`+` → New … session for a tool that is not installed: opens a tab running its maker's
        own installer (Anthropic's, OpenAI's, Google's), into the user's folder, no admin.
        Returns {'id': ...} or {'error': ...}."""
        urls = {'claude': 'https://claude.ai/install', 'codex': 'https://chatgpt.com/codex/install',
                'agy': 'https://antigravity.google/cli/install'}
        if tool not in urls:
            return {'error': f'unknown tool {tool}'}
        name = 'Install ' + discuss.LABELS[tool]
        if WINDOWS:
            # PowerShell runs the tab itself, from a script file: through cmd.exe the quotes
            # of -Command "…" were mangled (PowerShell only printed the line), and Windows
            # security refused -EncodedCommand ("access denied").
            script = os.path.join(tempfile.gettempdir(), f'amc-install-{tool}.ps1')
            with open(script, 'w', encoding='utf-8-sig') as f:
                # A PowerShell of its own: the installers end with `exit`, which here would close
                # the tab before its last lines could be read. HOME set to the user's folder for
                # it: Claude Code's installer puts claude.exe under %HOME%\.local\bin, and some
                # apps (Cadence: D:\Cadence\SPB_Data) set HOME elsewhere, where neither AMC
                # (refresh_path) nor the user looks.
                f.write("$env:HOME = $env:USERPROFILE\r\n"
                        f"powershell -NoProfile -ExecutionPolicy Bypass -Command 'irm {urls[tool]}.ps1 | iex'\r\n"
                        "Write-Host ''\r\nRead-Host 'Press Enter to close'\r\n")
            argv = ['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', script]
            return self._run_tab(f'install-{tool}', name, tool, [], argv)
        shell = 'sh' if tool == 'codex' else 'bash'
        cmd = f'(curl -fsSL {urls[tool]}.sh || wget -qO- {urls[tool]}.sh) | {shell}'
        return self._run_tab(f'install-{tool}', name, tool, [cmd])

    def _run_tab(self, tid, name, tool, cmds, argv=None):
        """A tab not in agents.json running `cmds` one after another (or `argv`, which waits
        itself), then waiting for Enter and going away. PATH is read again after it, for
        what an installer added."""
        if tid in self._terms:
            return {'id': tid}
        if argv:
            pass
        elif WINDOWS:
            argv = ['cmd.exe', '/c', ' & '.join(cmds + ['echo.', 'pause'])]
        else:
            argv = ['/bin/sh', '-c', '; '.join(cmds + ['echo', 'printf "Press Enter to close"', 'read x'])]
        self._extra[tid] = {'tool': tool, 'name': name}
        def ended(tid, term):
            self._extra.pop(tid, None)
            refresh_path()
            # Its output to the log (amc-web.log on Windows), so a tab that closed is not a mystery.
            with self._out_lock:
                out = (self._hist.get(tid) or {}).get('buf', '')
            print(f'--- {name} ended after {(datetime.now() - term.started).seconds} s; last output:\n'
                  + re.sub(r'\x1b\[[0-9;?]*[A-Za-z]', '', out)[-3000:], file=sys.stderr, flush=True)
            self._exited(tid, term)
        try:
            with self._start_lock:
                self._terms[tid] = Term(tid, argv, self._output, ended)
        except Exception as e:
            self._extra.pop(tid, None)
            print(f'--- {name} could not start: {e!r}  argv={argv}', file=sys.stderr, flush=True)
            return {'error': f'could not start: {e}'}
        return {'id': tid}

    # --- ⚙ → Remote Access: Tailscale, then the phone (8770) and remote desktop (8771) pages

    def remote_access(self):
        """Where remote access stands: {'installed', 'ip', 'on', 'phone', 'desktop'}, the last
        two the links to open on the other device (its address and token in them)."""
        refresh_path()
        installed = bool(shutil.which('tailscale'))
        ip = remote.tailscale_ip() if installed else None
        conf = self._config.get('remote') or {}
        on = bool(conf.get('token')) and getattr(self, '_remote_on', False)
        peer, bt = self._config.get('peer') or {}, self._config.get('bluetooth') or {}
        # A computer linked before the list kept names: its Tailscale device name.
        bt_names = bt_link.paired_names() if any(not p.get('name') for p in self._bt_peers()) else {}
        names = remote.tailscale_names() if installed and any(not p.get('name') for p in self._peers()) else {}
        out = {'installed': installed, 'ip': ip, 'on': on, 'phone': '', 'desktop': '',
               'token': conf.get('token', '') if on else '',
               'peer': {'address': peer.get('address', ''), 'token': bool(peer.get('token'))},
               'peers': [{'name': p.get('name') or names.get(p['address']) or p['address'], 'address': p['address'],
                          'active': p['address'] == peer.get('address')} for p in self._peers()],
               'bluetooth': {k: bt.get(k) for k in ('peer', 'channel', 'peerChannel')},
               'groups': self.groups.view(),
               'btPeers': [{'name': p.get('name') or bt_names.get(p['peer']) or p['peer'], 'address': p['peer'],
                            'channel': p['peerChannel'], 'active': p['peer'] == bt.get('peer')}
                           for p in self._bt_peers()]}
        if on and ip:
            host = conf.get('host') or ip
            out['phone'] = f"http://{host}:{conf.get('port') or remote.PORT}/#t={conf['token']}"
            if conf.get('desktopPort'):
                out['desktop'] = f"http://{host}:{conf['desktopPort']}/#t={conf['token']}"
        return out

    def install_tailscale(self):
        """A tab running Tailscale's own installer (it asks for the admin password), then its
        login (a link to open in the browser). Returns {'id': ...} or {'error': ...}."""
        if WINDOWS:
            script = os.path.join(tempfile.gettempdir(), 'amc-install-tailscale.ps1')
            with open(script, 'w', encoding='utf-8-sig') as f:
                f.write("$f = Join-Path $env:TEMP 'tailscale-setup.exe'\r\n"
                        "Write-Host 'Downloading Tailscale...'\r\n"
                        "$ProgressPreference = 'SilentlyContinue'\r\n"
                        "Invoke-WebRequest https://pkgs.tailscale.com/stable/tailscale-setup-latest.exe -OutFile $f -UseBasicParsing\r\n"
                        "Write-Host 'Finish the Tailscale installer, then log in in the Tailscale window.'\r\n"
                        "Start-Process $f -Wait\r\n"
                        "Write-Host ''\r\nRead-Host 'Press Enter to close'\r\n")
            argv = ['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', script]
            return self._run_tab('install-tailscale', 'Install Tailscale', 'tailscale', [], argv)
        return self._run_tab('install-tailscale', 'Install Tailscale', 'tailscale',
                             ['(curl -fsSL https://tailscale.com/install.sh || wget -qO- https://tailscale.com/install.sh) | sh',
                              'sudo tailscale up'])

    def tailscale_login(self):
        """A tab running `tailscale up`: it prints a link to log in with in the browser."""
        return self._run_tab('tailscale-login', 'Tailscale login', 'tailscale',
                             ['tailscale up' if WINDOWS else 'sudo tailscale up'])

    def enable_remote(self):
        """Turns remote access on: a new token (and the remote desktop on 8771) in
        hud-config.json's "remote" when there is none, and starts serving now."""
        if getattr(self, '_remote_on', False):
            return self.remote_access()        # on already: its servers keep their conf
        path = os.path.join(HERE, 'hud-config.json')
        config = load_json(path) or {}
        conf = config.get('remote') or {}
        if not conf.get('token'):
            conf['token'] = secrets.token_urlsafe(24)
            conf.setdefault('desktopPort', 8771)
            config['remote'] = conf
            with open(path + '.tmp', 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
                f.write('\n')
            os.replace(path + '.tmp', path)
        self._config['remote'] = conf
        if not getattr(self, '_remote_on', False):
            remote.start(self, conf, os.path.join(HERE, 'web'))
            self._remote_on = True
        return self.remote_access()

    def new_token(self):
        """⚙ → Remote Access → New token: a new one in hud-config.json, the old links stop
        working at once (the servers read the token from the same "remote" dict)."""
        conf = self._config.get('remote')
        if not conf or not conf.get('token'):
            return self.remote_access()
        path = os.path.join(HERE, 'hud-config.json')
        config = load_json(path) or {}
        token = secrets.token_urlsafe(24)
        config.setdefault('remote', {})['token'] = token
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
            f.write('\n')
        os.replace(path + '.tmp', path)
        conf['token'] = token
        return self.remote_access()

    # ⚙ → Remote Access → Linked computers: each one linked is kept in hud-config.json's
    # "peers" ({name, address, token}), so going back to one needs no address or token again;
    # "peer" is the one in use, which peer_send.py sends to over Tailscale.

    def _peers(self, config=None):
        """The linked computers, with the one in use from before there was a list among them."""
        config = config if config is not None else self._config
        peers = [p for p in (config.get('peers') or []) if p.get('address')]
        peer = config.get('peer') or {}
        if peer.get('address') and not any(p['address'] == peer['address'] for p in peers):
            peers.append({'address': peer['address'], 'token': peer.get('token', '')})
        return peers

    def _save_peers(self, peers, active):
        path = os.path.join(HERE, 'hud-config.json')
        config = load_json(path) or {}
        config['peers'] = peers
        if not peers:
            config.pop('peers', None)
        if active:
            config['peer'] = {k: active[k] for k in ('address', 'token')}
        else:
            config.pop('peer', None)
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
            f.write('\n')
        os.replace(path + '.tmp', path)
        for k in ('peers', 'peer'):
            if k in config:
                self._config[k] = config[k]
            else:
                self._config.pop(k, None)
        return self.remote_access()

    def set_peer(self, address, token):
        """Links a computer: its Tailscale address and its remote access token, pasted once, then
        the one in use. Its name is its Tailscale device name. An empty token keeps the one kept
        for that address."""
        address, token = str(address or '').strip(), str(token or '').strip()
        peers = self._peers()
        old = next((p for p in peers if p['address'] == address), None)
        if not address or not (token or (old or {}).get('token')):
            return {'error': 'both its Tailscale address and its token are needed'}
        entry = {'name': remote.tailscale_names().get(address) or (old or {}).get('name') or address,
                 'address': address, 'token': token or old['token']}
        peers = [p for p in peers if p['address'] != address] + [entry]
        return self._save_peers(peers, entry)

    def use_peer(self, address):
        """A linked computer becomes the one messages go to, with its kept token."""
        peers = self._peers()
        entry = next((p for p in peers if p['address'] == address), None)
        if not entry:
            return {'error': f'{address} is not linked'}
        return self._save_peers(peers, entry)

    def forget_peer(self, address):
        """Unlinks a computer: its token is gone from here. When it was the one in use, none is."""
        peers = self._peers()
        active = (self._config.get('peer') or {}).get('address')
        rest = [p for p in peers if p['address'] != address]
        keep = next((p for p in rest if p['address'] == active), None)
        return self._save_peers(rest, keep)

    # ⚙ → Remote Access → Bluetooth backup: each computer linked is kept in hud-config.json's
    # "btPeers" ({name, peer, peerChannel}); "bluetooth" holds the one in use and the channel
    # this computer listens on, which bt_link reads.

    def _bt_peers(self, config=None):
        config = config if config is not None else self._config
        peers = [p for p in (config.get('btPeers') or []) if p.get('peer')]
        bt = config.get('bluetooth') or {}
        if bt.get('peer') and not any(p['peer'] == bt['peer'] for p in peers):
            peers.append({'peer': bt['peer'], 'peerChannel': bt_link.peer_channel(bt)})
        return peers

    def _save_bt(self, peers, active, channel=None):
        path = os.path.join(HERE, 'hud-config.json')
        config = load_json(path) or {}
        old = dict(self._config.get('bluetooth') or {})
        bt = {k: v for k, v in (config.get('bluetooth') or {}).items() if k not in ('peer', 'peerChannel')}
        if channel is not None:
            bt['channel'] = channel
        if active:
            bt.update(peer=active['peer'], peerChannel=active['peerChannel'])
        config['btPeers'] = peers
        if not peers:
            config.pop('btPeers', None)
        if bt:
            config['bluetooth'] = bt
        else:
            config.pop('bluetooth', None)
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
            f.write('\n')
        os.replace(path + '.tmp', path)
        for k in ('btPeers', 'bluetooth'):
            if k in config:
                self._config[k] = config[k]
            else:
                self._config.pop(k, None)
        new = self._config.get('bluetooth') or {}
        out = self.remote_access()
        if (old.get('peer'), old.get('channel')) != (new.get('peer'), new.get('channel')) and new.get('peer'):
            out['note'] = 'saved: restart AMC (⚙ → Restart) to listen with it'
        elif old.get('peer') and not new.get('peer'):
            out['note'] = 'no Bluetooth backup now: restart AMC (⚙ → Restart) to stop listening'
        return out

    # ⚙ → Remote Access → Groups (amc_groups.py): computers whose AMCs may message each other.

    @property
    def groups(self):
        if getattr(self, '_groups', None) is None:
            self._groups = amc_groups.Groups(self)
        return self._groups

    def _set_config(self, key, value):
        """Keeps `value` as `key` in hud-config.json (an empty one removes the key)."""
        path = os.path.join(HERE, 'hud-config.json')
        config = load_json(path) or {}
        if value:
            config[key] = value
        else:
            config.pop(key, None)
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
            f.write('\n')
        os.replace(path + '.tmp', path)
        if value:
            self._config[key] = value
        else:
            self._config.pop(key, None)

    def _group_result(self, err):
        out = self.remote_access()
        if err:
            out['error'] = err
        return out

    def create_group(self, name):
        first = not self.groups.all()
        err = self.groups.create(name)
        if not err and first:
            self.groups.start()
        return self._group_result(err)

    def group_candidates(self, name):
        return self.groups.candidates(name)

    def invite_to_group(self, name, address):
        err = self.groups.invite(name, address)
        out = self._group_result(err)
        if not err:
            out['note'] = 'asked: it joins once Allow is clicked in its AMC'
        return out

    def remove_from_group(self, name, address):
        return self._group_result(self.groups.remove(name, address))

    def leave_group(self, name):
        return self._group_result(self.groups.remove(name, self.groups.me()['address']))

    def join_requests(self):
        return self.groups.pending()

    def answer_join(self, code, allow):
        err = self.groups.answer(code, bool(allow))
        if not err and allow and len(self.groups.all()) == 1:
            self.groups.start()
        return {'error': err}

    def set_bluetooth(self, peer, channel, peer_channel):
        """Links a computer over Bluetooth (paired first): its address and the channels (this one
        listens on `channel`, the other on `peer_channel`), then the one in use. Its name is
        its paired device name."""
        peer = str(peer or '').strip().upper()
        if not re.fullmatch(r'([0-9A-F]{2}:){5}[0-9A-F]{2}', peer):
            return {'error': 'a Bluetooth address is six pairs, as AA:BB:CC:DD:EE:FF'}
        try:
            channel, peer_channel = int(channel), int(peer_channel)
        except (TypeError, ValueError):
            return {'error': 'the channels are numbers, 1 to 30'}
        if not (1 <= channel <= 30 and 1 <= peer_channel <= 30):
            return {'error': 'the channels are numbers, 1 to 30'}
        peers = self._bt_peers()
        old = next((p for p in peers if p['peer'] == peer), {})
        entry = {'name': bt_link.paired_names().get(peer) or old.get('name') or peer,
                 'peer': peer, 'peerChannel': peer_channel}
        return self._save_bt([p for p in peers if p['peer'] != peer] + [entry], entry, channel)

    def use_bluetooth(self, peer):
        peers = self._bt_peers()
        entry = next((p for p in peers if p['peer'] == peer), None)
        if not entry:
            return {'error': f'{peer} is not linked'}
        return self._save_bt(peers, entry)

    def forget_bluetooth(self, peer):
        """Unlinks a computer over Bluetooth; when it was the one in use, none is."""
        active = (self._config.get('bluetooth') or {}).get('peer')
        rest = [p for p in self._bt_peers() if p['peer'] != peer]
        return self._save_bt(rest, next((p for p in rest if p['peer'] == active), None))

    def set_developer_mode(self, on):
        """⚙ → Developer mode, kept as "developerMode" in hud-config.json (this computer only).
        The page asks for consent before turning it on."""
        path = os.path.join(HERE, 'hud-config.json')
        config = load_json(path) or {}
        if on:
            config['developerMode'] = True
        else:
            config.pop('developerMode', None)
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
            f.write('\n')
        os.replace(path + '.tmp', path)
        if on:
            self._config['developerMode'] = True
        else:
            self._config.pop('developerMode', None)

    def update_commits(self):
        """Developer mode's Update: GitHub master's last 30 commits, newest first, as
        {'commits': [{'hash', 'short', 'subject', 'date', 'tags', 'current'}]} or {'error': ...}."""
        if not self._config.get('developerMode'):
            return {'error': 'developer mode is off'}
        if not self._git() or not os.path.isdir(os.path.join(core.ROOT, '.git')):
            return {'error': 'not a git clone yet: turn developer mode off and press Update once'}
        try:
            r = self._fetch_version()
            if r.get('error') and r['error'] != 'no version tag on GitHub':
                return r
            log = self._run_git('log', 'origin/master', '-n', '30', '--date=format:%Y-%m-%d %H:%M',
                                '--format=%H%x1f%h%x1f%cd%x1f%s').stdout
            refs = self._run_git('for-each-ref', 'refs/tags', '--format=%(objectname) %(*objectname) %(refname:short)').stdout
            head = self._run_git('rev-parse', 'HEAD').stdout.strip()
        except subprocess.TimeoutExpired:
            return {'error': 'git took over 2 minutes'}
        tags = {}
        for line in refs.splitlines():
            obj, *rest = line.split()
            commit, name = (rest[0], rest[1]) if len(rest) == 2 else (obj, rest[0])   # annotated: the commit it points at
            tags.setdefault(commit, []).append(name)
        commits = []
        for line in log.splitlines():
            h, short, date, subject = line.split('\x1f', 3)
            commits.append({'hash': h, 'short': short, 'date': date, 'subject': subject,
                            'tags': tags.get(h, []), 'current': h == head})
        return {'commits': commits}

    def update(self, commit=None):
        """⚙ → Update: this folder (a clone of the GitHub repo) moves forward to the newest
        version tag on GitHub's master, never to commits after it, which may still have bugs.
        A copy already past that tag stays where it is. Installs git first when there is none,
        and makes a folder that is not a clone (a downloaded zip, a copy) one first (_make_clone).
        In developer mode `commit` is any commit of GitHub's master, newer or older (_move_to_commit).
        Returns {'text': what happened} or {'error': ...}; the new code runs after a restart,
        which shows what it brought (update_note)."""
        if commit and not self._config.get('developerMode'):
            return {'error': 'developer mode is off'}
        if not self._git():
            err = self._install_git()
            if err or not self._git():
                return {'error': err or 'git is not installed'}
        old = self._changelog()
        if not os.path.isdir(os.path.join(core.ROOT, '.git')):
            r = self._make_clone()
        else:
            r = self._move_to_commit(str(commit)) if commit else self._move_to_tag()
        if r.get('restart'):
            self._save_update_note(r['tag'], old)
        return r

    def _move_to_commit(self, commit):
        """Developer mode: master moves to `commit` of GitHub's master, newer or older than now.
        Not when this copy has commits of its own (they would be lost) or is on another
        branch; changes not committed stay, unless the move would overwrite them (reset --keep)."""
        if not re.fullmatch(r'[0-9a-f]{7,40}', commit):
            return {'error': f'not a commit: {commit}'}
        try:
            if self._run_git('symbolic-ref', '--short', '-q', 'HEAD').stdout.strip() != 'master':
                return {'error': 'this copy is not on the master branch'}
            if self._run_git('merge-base', '--is-ancestor', commit, 'origin/master').returncode:
                return {'error': f'{commit[:7]} is not on GitHub\'s master'}
            if self._run_git('rev-list', '-n', '1', 'origin/master..HEAD').stdout.strip():
                return {'error': 'this copy has commits that are not on GitHub; they would be lost'}
            if self._run_git('rev-parse', 'HEAD').stdout.strip() == self._run_git('rev-parse', commit).stdout.strip():
                return {'text': 'Already on that commit'}
            r = self._run_git('reset', '-q', '--keep', commit)
            label = self._run_git('describe', '--tags', '--always', commit).stdout.strip() or commit[:7]
        except subprocess.TimeoutExpired:
            return {'error': 'git took over 2 minutes'}
        out = (r.stdout + r.stderr).strip()
        if r.returncode:
            return {'error': out.splitlines()[-1] if out else 'git reset failed'}
        return {'text': f'Updated to {label}', 'restart': True, 'tag': label}

    def _move_to_tag(self):
        try:
            r = self._fetch_version()
            if r.get('error'):
                return r
            tag = r['tag']
            if self._run_git('merge-base', '--is-ancestor', tag, 'HEAD').returncode == 0:
                return {'text': 'Already up to date'}
            r = self._run_git('merge', '-q', '--ff-only', tag)
            out = (r.stdout + r.stderr).strip()
            moved, backup = [], None
            blocking = self._blocking_files(out) if r.returncode else []
            if blocking:
                # Files of this copy changed here, or there but not tracked, that the new
                # version would overwrite: git stops ("Aborting", issue #7). They go to
                # .update-backup/<time>/, as on the first Update, and the update goes on.
                backup = os.path.join(core.ROOT, '.update-backup', datetime.now().strftime('%Y%m%d-%H%M%S'))
                for f in blocking:
                    src = os.path.join(core.ROOT, f)
                    if not os.path.isfile(src):
                        continue
                    os.makedirs(os.path.dirname(os.path.join(backup, f)), exist_ok=True)
                    shutil.copy2(src, os.path.join(backup, f))
                    if self._run_git('ls-files', '--error-unmatch', '--', f).returncode == 0:
                        self._run_git('checkout', '--', f)
                    else:
                        os.remove(src)
                    moved.append(f)
                r = self._run_git('merge', '-q', '--ff-only', tag)
                out = (r.stdout + r.stderr).strip()
        except subprocess.TimeoutExpired:
            return {'error': 'git took over 2 minutes'}
        except OSError as e:
            return {'error': f'could not move a changed file aside: {e}'}
        if r.returncode:
            return {'error': self._git_reason(out) or 'git merge failed'}
        text = f'Updated to {tag}'
        if moved:
            text += f"; your changed files ({', '.join(moved)}) are in {os.path.relpath(backup, core.ROOT)}"
        return {'text': text, 'restart': True, 'tag': tag}

    @staticmethod
    def _blocking_files(out):
        """The files git lists as in the way of a merge: changed here, or not tracked here."""
        files, listing = [], False
        for line in out.splitlines():
            if line.startswith('error:') and 'would be overwritten' in line:
                listing = True
            elif listing and line.startswith(('\t', '    ')):
                files.append(line.strip())
            else:
                listing = False
        return files

    @staticmethod
    def _git_reason(out):
        """Git's own error lines, not its last word alone ("Aborting" says nothing)."""
        lines = [l.strip() for l in out.splitlines() if l.strip() and l.strip() != 'Aborting']
        return '; '.join(lines[:4])

    @staticmethod
    def _changelog():
        try:
            with open(os.path.join(core.ROOT, 'CHANGELOG.md'), encoding='utf-8') as f:
                return f.read()
        except OSError:
            return ''

    @staticmethod
    def _whats_new(old, new):
        """The titles of the changelog `new`'s sections that `old` does not have, newest first,
        without their dates. Only the newest when the two have none in common (no old
        changelog: not the whole history)."""
        known = set(re.findall(r'^## .*$', old, re.M))
        titles = re.findall(r'^## .*$', new, re.M)
        fresh = [t for t in titles[:next((i for i, t in enumerate(titles) if t in known), 1)]]
        return [re.sub(r'^## (?:\d{4}-\d\d-\d\d – )?', '', t).strip() for t in fresh]

    def _save_update_note(self, tag, old):
        """Kept in a file for the restarted AMC. An update that worked is not undone by this failing."""
        try:
            with open(UPDATE_NOTE, 'w', encoding='utf-8') as f:
                json.dump({'version': tag, 'changes': self._whats_new(old, self._changelog())}, f, ensure_ascii=False)
        except OSError:
            pass

    def update_note(self):
        """What the last Update brought, for the popup after its restart, or None. Once: the
        file goes as it is read."""
        note = load_json(UPDATE_NOTE)
        try:
            os.remove(UPDATE_NOTE)
        except OSError:
            pass
        return note or None

    def _fetch_version(self):
        """Fetches GitHub's master and tags (--force: a tag can be moved after a fix).
        Returns {'tag': the newest version tag on master} or {'error': ...}."""
        r = self._run_git('fetch', '-q', '--tags', '--force', 'origin', 'master')
        if r.returncode:
            out = (r.stdout + r.stderr).strip()
            return {'error': f"git fetch: {out.splitlines()[-1] if out else 'failed'}"}
        tags = self._run_git('tag', '--merged', 'origin/master', '--list', 'v*', '--sort=-v:refname').stdout.split()
        return {'tag': tags[0]} if tags else {'error': 'no version tag on GitHub'}

    def _run_git(self, *args):
        kw = {'creationflags': subprocess.CREATE_NO_WINDOW} if WINDOWS else {}
        # git writes UTF-8 (a commit subject's ⚙); Windows would read it in its own code page
        # (cp950 on a Chinese one) and fail on it.
        # Its messages in English, whatever the system's language, so the files it lists as in
        # an update's way can be read (_blocking_files); paths unquoted, as they are.
        env = {**os.environ, 'LC_ALL': 'C', 'LANGUAGE': 'C'}
        return subprocess.run([self._git(), '-c', 'core.quotepath=false', '-C', core.ROOT, *args], capture_output=True,
                              text=True, encoding='utf-8', errors='replace', timeout=120, stdin=subprocess.DEVNULL,
                              env=env, **kw)

    def _make_clone(self):
        """Turns this folder into a clone of REPO_URL at the newest version tag on master. Your
        own files (agents.json, hud-config.json, tasks.md ... all in .gitignore) are left as they
        are; a file of the tools that differs from GitHub's is copied to .update-backup/<time>/
        first, then replaced by GitHub's."""
        try:
            for step in (('init', '-q'), ('remote', 'add', 'origin', REPO_URL)):
                r = self._run_git(*step)
                if r.returncode:
                    out = (r.stdout + r.stderr).strip()
                    return {'error': f"git {step[0]}: {out.splitlines()[-1] if out else 'failed'}"}
            version = self._fetch_version()
            if version.get('error'):
                return version
            r = self._run_git('reset', '-q', version['tag'])
            if r.returncode:
                out = (r.stdout + r.stderr).strip()
                return {'error': f"git reset: {out.splitlines()[-1] if out else 'failed'}"}
            changed = [f for f in self._run_git('diff', '--name-only', '-z').stdout.split('\0') if f]
            backup = os.path.join(core.ROOT, '.update-backup', datetime.now().strftime('%Y%m%d-%H%M%S'))
            for f in changed:
                src = os.path.join(core.ROOT, f)
                if os.path.isfile(src):
                    os.makedirs(os.path.dirname(os.path.join(backup, f)), exist_ok=True)
                    shutil.copy2(src, os.path.join(backup, f))
            for step in (('checkout', '-q', '--', '.'), ('branch', '-q', '-M', 'master'),
                         ('branch', '-q', '--set-upstream-to=origin/master', 'master')):
                r = self._run_git(*step)
                if r.returncode:
                    out = (r.stdout + r.stderr).strip()
                    return {'error': f"git {step[0]}: {out.splitlines()[-1] if out else 'failed'}"}
        except subprocess.TimeoutExpired:
            return {'error': 'git took over 2 minutes'}
        return {'text': f"Updated to {version['tag']} (this folder is now a git clone)", 'restart': True, 'tag': version['tag']}

    def restart(self):
        """⚙ → Update: closes this window the way its close button does (its tabs end, their
        conversations kept) and, once this process is gone, starts the launcher, which opens
        a new one that resumes them. The waiting is done by a small detached helper."""
        pid = os.getpid()
        if WINDOWS:
            q = lambda p: "'" + p.replace("'", "''") + "'"
            helper = os.path.join(tempfile.gettempdir(), 'amc-restart.ps1')
            with open(helper, 'w', encoding='utf-8-sig') as f:
                f.write(f"Wait-Process -Id {pid} -Timeout 60 -ErrorAction SilentlyContinue\r\n"
                        f"& {q(os.path.join(LAUNCHER_DIR, 'launch-agents.ps1'))}\r\n")
            argv = ['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-WindowStyle', 'Hidden',
                    '-File', helper]
            # A hidden console of its own (PowerShell does not run with none, DETACHED_PROCESS),
            # and out of this process's job when allowed, so it outlives this window.
            base = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP
            try:
                subprocess.Popen(argv, creationflags=base | subprocess.CREATE_BREAKAWAY_FROM_JOB,
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except OSError:
                subprocess.Popen(argv, creationflags=base,
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            subprocess.Popen(['sh', '-c', 'while kill -0 "$1" 2>/dev/null; do sleep 0.3; done; exec "$2" "$3"',
                              'sh', str(pid), sys.executable, os.path.join(LAUNCHER_DIR, 'launch-agents.py')],
                             start_new_session=True, stdin=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f'restart: helper started, closing pid {pid}', file=sys.stderr, flush=True)

        def close():
            time.sleep(0.5)                # this call answers the page first
            try:
                self._window.destroy()
            except Exception as e:
                print(f'restart: could not close the window: {e!r}', file=sys.stderr, flush=True)
                os._exit(0)
        threading.Thread(target=close, daemon=True).start()

    def open_path(self, tries):
        """A path clicked in a terminal: the first of `tries` that exists, opened with its
        default app. One that would run rather than open (a program, a script): its folder
        instead, as a click on a path must not start anything. Returns None or what went wrong."""
        for path in tries:
            path = os.path.expanduser(str(path).strip())
            if not os.path.isabs(path) or not os.path.exists(path):
                continue
            if os.path.isfile(path) and path.lower().endswith(RUNS_WHEN_OPENED):
                path = os.path.dirname(path)
            if WINDOWS:
                os.startfile(path)
            else:
                subprocess.Popen(['open' if sys.platform == 'darwin' else 'xdg-open', path],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
            return None
        return f'no such file: {tries[0]}' if tries else 'no path'

    def open_url(self, url):
        """A web link clicked in a terminal: the default browser. http(s) only, as the text of
        a link comes from whatever ran in that terminal. Returns None or what went wrong."""
        url = str(url).strip()
        if not re.fullmatch(r'https?://\S+', url, re.I):
            return f'not a web link: {url}'
        if WINDOWS:
            os.startfile(url)
        else:
            subprocess.Popen(['open' if sys.platform == 'darwin' else 'xdg-open', url],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        return None

    def open_remote_desktop(self, address):
        """A row of the link above Tasks, double-clicked: that computer's remote desktop page in
        the browser, with its token when this computer keeps one (⚙ → Remote Access → Direct
        link); without, the page asks for it."""
        address = str(address or '').strip()
        if not re.fullmatch(r'[0-9.]+', address):
            return 'no Tailscale address for that computer'
        token = next((p.get('token') for p in self._peers() if p['address'] == address), '')
        return self.open_url(f'http://{address}:8771/' + (f'#t={token}' if token else ''))

    def send_feedback(self, page=None):
        """⚙ → Send feedback: a new GitHub issue in the default browser, its form filled in
        with this copy's version, settings and last errors (feedback_url)."""
        self.open_url(self.feedback_url(page))

    def feedback_url(self, page=None):
        """The new-issue link with a filled-in title and body, for someone who would not know
        what to write: a few questions for them, then what went wrong as AMC saw it (errors of
        this run first) and what it runs on. Nothing is sent from here: they read it and send
        it on GitHub. `page`: what the page knows, {'theme', 'layout', 'view', 'errors'}.
        Left out: the remote token, session names (each becomes its tool), what was typed or
        shown in a tab, and the home folder's name."""
        from urllib.parse import quote
        import platform
        page = page if isinstance(page, dict) else {}
        home, sessions = os.path.expanduser('~'), core.agents()
        names = sorted({(e.get('name') or '', e.get('tool') or 'claude') for e in sessions if len(e.get('name') or '') >= 3},
                       key=lambda n: -len(n[0]))

        def clean(text):
            text = str(text).replace(home, '~')
            for name, tool in names:
                text = text.replace(name, f'<a {tool} session>')
            token = (self._config.get('remote') or {}).get('token')
            if token:
                text = text.replace(token, '<token>')
            return re.sub(r'#t=[\w-]+', '#t=<token>', text)

        def tool_version(cmd):
            exe = shutil.which(cmd)
            if not exe:
                return 'not installed'
            try:
                kw = {'creationflags': subprocess.CREATE_NO_WINDOW} if WINDOWS else {}
                r = subprocess.run([exe, '--version'], capture_output=True, text=True, timeout=5,
                                   stdin=subprocess.DEVNULL, **kw)
                return ((r.stdout or r.stderr).strip().splitlines() or ['?'])[0][:60]
            except Exception:
                return 'installed'

        def package(name):
            try:
                import importlib.metadata
                return importlib.metadata.version(name)
            except Exception:
                return '-'

        def details(summary, rows):
            return ['', f'<details><summary>{summary}</summary>', '', '```', *rows, '```', '</details>'] if rows else []

        tools = {}
        for e in sessions:
            t = e.get('tool') or 'claude'
            tools[t] = tools.get(t, 0) + 1
        conf = self._config
        settings = {k: conf[k] for k in ('defaultTool', 'costCap5h', 'costCapWeek', 'weekResetWeekday', 'weekResetHour')
                    if k in conf}
        settings['remote access'] = 'on' if (conf.get('remote') or {}).get('token') else 'off'
        settings['developer mode'] = 'on' if conf.get('developerMode') else 'off'
        now, before = self._recent_errors()
        shown = [str(x) for x in (page.get('errors') or [])][-10:]
        version = self._version() or '?'
        head = [
            '### What happened',
            '<!-- Answer in your own words, in any language. A screenshot helps: paste it here. -->',
            '1. What were you doing?', '', '2. What did you expect?', '', '3. What happened instead?', '', '',
            '### Filled in by Agent Mission Control',
            '<!-- Read it before you submit: issues are public. Delete anything you do not want to share. -->',
        ]
        system = [
            '' if now or shown or before else '- No errors were recorded.',
            f'- AMC: {version}',
            f'- System: {platform.platform()}, Python {platform.python_version()}',
            f'- Packages: pywebview {package("pywebview")}, ' +
            (f'pywinpty {package("pywinpty")}' if WINDOWS else f'ptyprocess {package("ptyprocess")}'),
            f'- Tools: claude {tool_version("claude")}; codex {tool_version("codex")}; agy {tool_version("agy")}',
            f'- Sessions in agents.json: {len(sessions)} ' + '(' + ', '.join(f'{t} {n}' for t, n in sorted(tools.items())) + ')',
            '- Page: ' + ', '.join(f'{k} {page[k]}' for k in ('layout', 'theme', 'view') if page.get(k)),
            '- Settings: ' + ', '.join(f'{k} {v}' for k, v in settings.items()),
        ]
        compose = lambda old: clean('\n'.join([*head, *details('Errors in this run of AMC', now),
                                               *details('Errors and messages on the screen', shown),
                                               *details('Errors from an earlier run', old), *system]))
        # Only the version: the errors are in the body, and you write the rest yourself.
        title = clean(f'Problem in AMC {version}')
        # GitHub takes a link of about 8000 characters at most: an earlier run's errors go first,
        # then lines from the end.
        body = compose(before)
        while len(quote(body)) + len(quote(title)) > 7000 and before:
            before = before[:-1]
            body = compose(before)
        while len(quote(body)) + len(quote(title)) > 7000 and '\n' in body:
            body = body[:body.rindex('\n')]
        return f'{FEEDBACK_URL}?title={quote(title)}&body={quote(body)}'

    @staticmethod
    def _recent_errors(blocks=3, lines=25):
        """From amc-web.log: (this run's, an earlier run's) last few problems, each a whole
        traceback, a tab that could not start (without its command line), or a tab that ended
        within 15 s (its last lines: what the tool said). Not the remote servers' dropped
        connections (a phone going to sleep), which come from several threads at once."""
        try:
            with open(LOG, encoding='utf-8', errors='replace') as f:
                f.seek(max(0, LOG_START - 100_000))
                old = f.read(max(0, LOG_START - f.tell()))
                new = f.read()
        except OSError:
            return [], []

        def problems(text):
            text, found, i = text.splitlines(), [], 0
            while i < len(text):
                line = text[i]
                if line.startswith('Traceback'):
                    j = i + 1
                    while j < len(text) and (text[j].startswith((' ', '\t')) or not text[j].strip()):
                        j += 1
                    block = text[i:j + 1]
                    if (re.match(r'\w+(Error|Exception|Interrupt)\b', block[-1])
                            and not re.match(r'(ConnectionReset|BrokenPipe|ConnectionAborted)Error', block[-1])
                            and not any('socketserver.py' in b or 'http/server.py' in b for b in block)):
                        found.append(block[-lines:])
                    i = j + 1
                    continue
                if line.startswith('---') and 'could not start' in line:
                    found.append([line.split('  argv=')[0][:300]])
                m = re.match(r'--- .* ended after (\d+) s; last output:', line)
                if m and int(m[1]) < 15:
                    j = i + 1
                    while j < len(text) and not text[j].startswith(('---', 'Traceback', 'restart:')):
                        j += 1
                    said = [t.rstrip() for t in text[i + 1:j] if t.strip()][-6:]
                    found.append([line, *('    ' + t[:200] for t in said)])
                    i = j
                    continue
                i += 1
            return [row for block in found[-blocks:] for row in block + ['']][:-1]
        return problems(new), problems(old)[-lines:]

    def fork_session(self, sid, name, replace=False):
        """Adds a session named `name` to agents.json that starts from session `sid`'s
        conversation so far, with its model and tool, and starts its tab; `sid` goes on
        unchanged. Claude: claude --fork-session; Codex: codex fork <its thread>; Antigravity
        has no fork. Returns {'id': ...} or {'error': ...}."""
        name = ' '.join(str(name).split())
        if not name:
            return {'error': 'type a name'}
        source = next((e for e in core.agents() if e['id'] == sid), None)
        if source and source['name'] == name:
            return {'error': 'give the fork another name than its source'}
        if any(e['name'] == name for e in core.agents()) and not replace:
            return {'exists': True, 'error': f"'{name}' already exists"}
        if is_agy(source):
            return {'error': 'Antigravity cannot fork a session'}
        if is_codex(source):
            if not codex_thread(source):
                return {'error': 'that session has no conversation yet'}
            entry = {'name': name, 'id': str(uuid.uuid4()), 'window': 1, 'tool': 'codex',
                     'fork_of': codex_thread(source)}
        elif not transcript_path(sid):
            return {'error': 'that session has no conversation yet'}
        else:
            entry = {'name': name, 'id': str(uuid.uuid4()), 'window': 1, 'fork_of': sid}
        if source and source.get('model'):
            entry['model'] = source['model']
        self._add_entry(entry)
        try:
            self._start(entry)
        except Exception as e:
            return {'error': str(e)}
        return {'id': entry['id']}

    def _add_entry(self, entry):
        """Adds `entry` to agents.json; one with the same name is replaced in its place (its
        tab closed, its pins dropped; its conversation stays in its tool's history)."""
        sessions = core.agents()
        i = next((n for n, e in enumerate(sessions) if e['name'] == entry['name']), None)
        if i is None:
            sessions.append(entry)
        else:
            self._forget(sessions[i]['id'])
            sessions[i] = entry
        core.save_agents(sessions)

    def _forget(self, sid):
        self._asleep.discard(sid)
        term = self._terms.get(sid)
        if term:
            term.close()
        if sid in self.pins():
            self._edit_pins(sid, lambda ps: [])

    def delete_session(self, sid):
        """History → ✕: takes a closed session out of agents.json (and its pins). Its
        conversation stays in its tool's history. Returns None or what went wrong."""
        if sid in self._terms:
            return 'close its tab first'
        sessions = core.agents()
        if not any(e['id'] == sid for e in sessions):
            return 'not in agents.json'
        self._forget(sid)
        core.save_agents([e for e in sessions if e['id'] != sid])
        self._js('amc.syncTabs()')
        return None

    def write(self, tid, data):
        term = self._terms.get(tid)
        if term:
            term.write(data)

    def save_pasted_image(self, data_url):
        """An image pasted into a tab (a data: URL) saved as a file in the temp folder;
        returns its path, which the page types into the tab. None when it is no image."""
        m = re.fullmatch(r'data:image/(png|jpeg|gif|webp|bmp);base64,(.+)', data_url or '', re.S)
        if not m:
            return None
        folder = os.path.join(tempfile.gettempdir(), 'amc-paste')
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, f"paste-{datetime.now():%Y%m%d-%H%M%S-%f}.{m[1].replace('jpeg', 'jpg')}")
        with open(path, 'wb') as f:
            f.write(base64.b64decode(m[2]))
        return path

    def save_background(self, data_url):
        """⚙ → Theme → Background image…: the chosen picture (a data: URL) saved as
        web/user-background.<ext> in place of the last one, so the page here and the remote
        desktop's (which serves web/) both load it. Returns its file name, or None when it is
        no image."""
        m = re.fullmatch(r'data:image/(png|jpeg|gif|webp|bmp);base64,(.+)', data_url or '', re.S)
        if not m:
            return None
        self.remove_background()
        name = f"user-background.{m[1].replace('jpeg', 'jpg')}"
        with open(os.path.join(HERE, 'web', name), 'wb') as f:
            f.write(base64.b64decode(m[2]))
        return name

    def remove_background(self):
        web = os.path.join(HERE, 'web')
        for name in os.listdir(web):
            if name.startswith('user-background.'):
                try:
                    os.remove(os.path.join(web, name))
                except OSError:
                    pass
        shutil.rmtree(os.path.join(web, SLIDES), ignore_errors=True)

    def pick_background_folder(self):
        """⚙ → Theme → Background image… → Browse…: the system's folder dialog; the folder
        chosen, or None."""
        kind = webview.FileDialog.FOLDER if hasattr(webview, 'FileDialog') else webview.FOLDER_DIALOG
        got = self._window.create_file_dialog(kind)
        return got[0] if got else None

    def background_slide(self, folder, i, seed=None):
        """The slide show: picture `i` (counted round) of `folder`'s pictures, in name order,
        copied to web/user-background-slides/ for the page here and the remote desktop's to
        load; the one before it is removed. With `seed` (Shuffle) each round of the folder has
        its own random order, every picture once. Returns {name, i, at, count, file}, `at`
        being its place in name order, or {error}."""
        try:
            names = sorted((n for n in os.listdir(folder)
                            if os.path.splitext(n)[1].lower() in PICTURES and os.path.isfile(os.path.join(folder, n))),
                           key=str.lower)
        except (OSError, TypeError) as e:
            return {'error': f'cannot read the folder: {e.strerror if isinstance(e, OSError) else e}'}
        if not names:
            return {'error': 'no pictures in the folder (png, jpg, gif, webp, bmp)'}
        i, by_name = int(i), names
        if seed:
            names = shuffled(names, seed, i // len(names))
        else:
            i %= len(names)                # shuffled, i keeps counting: it says which round it is
        picture = names[i % len(names)]
        at = by_name.index(picture)
        out = os.path.join(HERE, 'web', SLIDES)
        os.makedirs(out, exist_ok=True)
        name = f'{at}{os.path.splitext(picture)[1].lower()}'
        for old in os.listdir(out):
            if old != name:
                try:
                    os.remove(os.path.join(out, old))
                except OSError:
                    pass
        try:
            shutil.copyfile(os.path.join(folder, picture), os.path.join(out, name))
        except OSError as e:
            return {'error': f'{picture}: {e.strerror}'}
        return {'name': f'{SLIDES}/{name}', 'i': i, 'at': at, 'count': len(names), 'file': picture}

    def paste_clipboard_image(self):
        """Linux: WebKitGTK gives the page's paste event no image, so the image on the
        clipboard is read through GTK (on its main thread) and saved like save_pasted_image.
        Returns its path, or None when the clipboard has no image. When GTK finds none,
        wl-paste (Wayland) or xclip (X11) are asked, and what the clipboard offered goes to
        the log (amc-web.log), so a paste that does nothing can be told apart."""
        if WINDOWS:
            return None
        folder = os.path.join(tempfile.gettempdir(), 'amc-paste')
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, f'paste-{datetime.now():%Y%m%d-%H%M%S-%f}.png')
        done, got, targets = threading.Event(), [], []
        try:
            import gi
            gi.require_version('Gtk', '3.0')
            gi.require_version('Gdk', '3.0')
            from gi.repository import Gdk, GLib, Gtk

            def read():
                try:
                    cb = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
                    got.append(cb.wait_for_image())
                    ok, atoms = cb.wait_for_targets()
                    targets.extend(a.name() for a in atoms or [])
                except Exception as e:
                    targets.append(f'GTK error: {e!r}')
                done.set()
                return False
            GLib.idle_add(read)
            if done.wait(5) and got and got[0]:
                got[0].savev(path, 'png', [], [])
                return path
        except Exception as e:
            targets.append(f'GTK error: {e!r}')
        # The clipboard tools, for what GTK in this window could not read.
        for argv in (['wl-paste', '--no-newline', '--type', 'image/png'],
                     ['xclip', '-selection', 'clipboard', '-target', 'image/png', '-out']):
            if not shutil.which(argv[0]):
                continue
            try:
                r = subprocess.run(argv, capture_output=True, timeout=5, stdin=subprocess.DEVNULL)
            except (OSError, subprocess.SubprocessError):
                continue
            if r.returncode == 0 and r.stdout.startswith(b'\x89PNG'):
                with open(path, 'wb') as f:
                    f.write(r.stdout)
                return path
        print(f"paste: no image on the clipboard; session {os.environ.get('XDG_SESSION_TYPE', '?')}, "
              f"GTK {'answered' if done.is_set() else 'did not answer'}, offered: {targets or 'nothing'}, "
              f"wl-paste {'found' if shutil.which('wl-paste') else 'missing'}, "
              f"xclip {'found' if shutil.which('xclip') else 'missing'}", file=sys.stderr, flush=True)
        return None

    def resize(self, tid, cols, rows):
        term = self._terms.get(tid)
        # Asked on every click and key (claimSize in the page): only a change goes to the terminal.
        if term and cols > 0 and rows > 0 and term.size != (int(cols), int(rows)):
            term.resize(int(cols), int(rows))

    def send(self, name, text):
        """A chat box: types `text` into the tab named `name` and submits it, opening the
        tab first when it is not running (and adding it to agents.json when it is one
        of CREATE_ON_SEND). Returns None or what went wrong."""
        entry = next((e for e in core.agents() if e['name'] == name), None)
        if not entry and name in CREATE_ON_SEND:
            entry = {'name': name, 'id': str(uuid.uuid4()), 'window': 1}
            tool = self.default_tool()['tool']
            if tool != 'claude':
                entry['tool'] = tool
            core.save_agents(core.agents() + [entry])
        if not entry:
            return f"no '{name}' in agents.json"
        if entry['id'] not in self._terms:
            err = self.open_tab(entry['id'])
            if err:
                return err
            self._js('amc.syncTabs()')
            if not self._wait_idle(entry['id']):
                return f"opened '{name}' - answer its tab, then send again"
        term = self._terms[entry['id']]
        # A newline inside the text is typed the way Claude Code documents it for any
        # terminal: a backslash, then Enter. Enter goes on its own after a pause, so it
        # lands as a submit, not as part of the typed text.
        lines = text.splitlines()
        for n, line in enumerate(lines):
            chunk = line + '\\' if n < len(lines) - 1 else line
            if chunk:
                term.write(chunk)
            time.sleep(0.3)
            term.write('\r')
            time.sleep(0.15)
        return None

    # --- page -> python: session list

    def snapshot(self):
        """Everything the page draws except the terminals, polled once a second."""
        u, snap = self._usage, self._usage['snap'] or {}
        listed = {e['id']: e for e in core.agents()}
        rows = []
        for s in self._sessions:
            slot = (snap.get('bySession') or {}).get(s['sid'])
            # Prefer real token activity when the scan saw any, otherwise the registry's updatedAt.
            updated = s['updated']
            if slot and slot.get('lastTs'):
                scanned = datetime.fromisoformat(slot['lastTs']).astimezone().replace(tzinfo=None)
                if not updated or scanned > updated:
                    updated = scanned
            entry = listed.get(s['sid'])
            rows.append({'sid': s['sid'], 'pid': s['pid'], 'name': s['name'], 'short': s.get('short') or s['sid'][:8],
                         'status': s['status'], 'color': STATUS_COLORS.get(s['status'], GREY),
                         'tokens': format_tokens(slot['block']['total']) if slot else '-',
                         'up': format_uptime(s['started']),
                         'updated': updated.strftime('%Y-%m-%d %H:%M:%S') if updated else '',
                         'listed': bool(entry), 'autoOpen': bool(entry and entry.get('autoOpen', True)),
                         'keepAwake': bool(entry and entry.get('keepAwake')),
                         'model': (entry or {}).get('model', ''),
                         'tool': (entry or {}).get('tool') or 'claude', 'models': self._models_for(entry),
                         'tab': s['sid'] in self._terms,
                         'headless': s['sid'] not in self._terms and headless(s['pid']),
                         'samples': list(self._samples.get(s['sid'], [])),
                         'turns': self._turn_count(s, (entry or {}).get('tool') or 'claude')})
        for sid in [e['id'] for e in listed.values() if e['id'] in self._asleep]:
            if any(r['sid'] == sid for r in rows):
                continue
            e = listed[sid]
            tool = e.get('tool') or 'claude'
            rows.append({'sid': sid, 'pid': '-', 'name': e['name'], 'short': sid[:8], 'status': 'hibernating',
                         'color': STATUS_COLORS['hibernating'], 'tokens': '-', 'up': '-', 'updated': '',
                         'listed': True, 'autoOpen': bool(e.get('autoOpen', True)), 'model': e.get('model', ''),
                         'keepAwake': bool(e.get('keepAwake')),
                         'tool': tool, 'models': self._models_for(e), 'tab': True, 'headless': False,
                         'samples': [], 'turns': self._ended_turns.get(sid, 0), 'asleep': True})
        camp = sum(r['turns'] for r in rows if not r.get('asleep')) + self._ended_turn_total(listed.values(), {s['sid'] for s in self._sessions})
        rows += self._discussion_rows()
        note = f"{len(rows)} active · sessions {datetime.now():%H:%M:%S}"
        if u['fetched']:
            note += f" · usage {u['fetched']:%H:%M:%S}"
            if u['account']:
                note += f" · account {u['account_at']:%H:%M:%S}"
            elif u['account_error']:
                note += f" · account: {u['account_error']}"
        return {'rows': rows, 'usage': self._usage_view(), 'note': note, 'camp': camp, 'bt': self._bt_view()}

    def _ended_turn_total(self, entries, running):
        """The turns of the agents.json sessions not running now (Relax mode's camp grows
        with all of them). An ended session's transcript does not grow, so each is counted
        once; one that runs again is counted live, and afresh when it ends."""
        total = 0
        for e in entries:
            sid, tool = e['id'], e.get('tool') or 'claude'
            if sid in running:
                self._ended_turns.pop(sid, None)
                continue
            if sid not in self._ended_turns:
                path = '' if tool == 'agy' else core.codex_rollout(sid) if tool == 'codex' else transcript_path(sid)
                self._ended_turns[sid] = self._turn_count({'sid': sid, 'transcript': path}, tool) if path else 0
            total += self._ended_turns[sid]
        return total

    def _turn_count(self, s, tool):
        """How many messages were typed into the session (Relax mode's building level), read
        on from where the last call stopped. Antigravity's conversations cannot be read: an
        hour open counts as AGY_TURNS_PER_HOUR."""
        if tool == 'agy':
            return int((datetime.now() - s['started']).total_seconds() / 3600 * AGY_TURNS_PER_HOUR) if s.get('started') else 0
        path = s.get('transcript') or self._transcripts.get(s['sid'])
        if not path:
            path = self._transcripts[s['sid']] = transcript_path(s['sid'])
        if not path:
            return 0
        done, n = self._turns.get(path, (0, 0))
        try:
            with open(path, 'rb') as f:
                f.seek(done)
                data = f.read()
        except OSError:
            return n
        data = data[:data.rfind(b'\n') + 1]   # a line still being written waits for the next call
        n += sum(1 for line in data.splitlines() if typed_message(line, tool))
        self._turns[path] = (done + len(data), n)
        return n

    def terminate(self, sid, pid):
        """Ends a session: its tab's process here, otherwise the process itself. A
        hibernating one only stops hibernating: its tab closes."""
        if sid in self._asleep:
            self._asleep.discard(sid)
            self._js('amc.syncTabs()')
            return
        term = self._terms.get(sid)
        if term:
            term.close()
            return
        try:
            os.kill(int(pid), signal.SIGTERM)
        except (OSError, ValueError):
            pass

    def set_auto_open(self, sid, on):
        core.set_auto_open(sid, bool(on))

    def set_keep_awake(self, sid, on):
        """Keep awake: the session never hibernates (agents.json "keepAwake")."""
        core.set_field(sid, 'keepAwake', bool(on))

    def hibernate(self, sid):
        """Right-click → Hibernate: puts an idle tab to sleep now, as 30 idle minutes would
        (see _hibernate_loop). Returns None, or why it was not."""
        term = self._terms.get(sid)
        entry = next((e for e in core.agents() if e.get('id') == sid), None)
        if not term or not entry:
            return 'no tab of this window'
        status = next((s['status'] for s in self._sessions if s['sid'] == sid), None)
        if status != 'idle':
            return f'it is {status or "starting"}: only an idle session hibernates'
        if is_codex(entry) and not codex_thread(entry) or is_agy(entry) and not agy_conversation(entry):
            return 'its conversation is not saved yet, so it could not wake into it'
        # As _hibernate_loop: never a session ticked Keep awake or with a command still running.
        if entry.get('keepAwake'):
            return 'Keep awake is ticked'
        if started_since(term.proc.pid, term.started.timestamp() + 60):
            return 'a command it started is still running'
        self._idle_since.pop(sid, None)
        self._asleep.add(sid)
        term.close()
        return None

    def move_session(self, sid, target, after):
        """Moves the agents.json session `sid` just before (or, `after`, just after)
        session `target`: the tab bar's order after a drag, kept for next time."""
        sessions = core.agents()
        moving = next((s for s in sessions if s.get('id') == sid), None)
        if not moving or sid == target:
            return
        sessions.remove(moving)
        at = next((i for i, s in enumerate(sessions) if s.get('id') == target), None)
        if at is None:
            return
        sessions.insert(at + 1 if after else at, moving)
        core.save_agents(sessions)

    def set_model(self, sid, model):
        """Saves the model the session starts with ('' = default). When its tab here is
        idle, the tab restarts so the model applies now; the conversation resumes. A busy
        or waiting session is not interrupted. Returns what happened."""
        entry = next((e for e in core.agents() if e['id'] == sid), None)
        if not entry:
            return 'not in agents.json'
        if model and model not in self._models_for(entry):
            return f"unknown model '{model}'"
        core.set_model(sid, model)
        entry = dict(entry, model=model)
        label = model or {'codex': 'Codex default', 'agy': 'Antigravity default'}.get(entry.get('tool'), 'Claude default')
        term = self._terms.get(sid)
        if not term:
            return f'model {label}: applies when the session next starts'
        if not any(s['sid'] == sid and s['status'] == 'idle' for s in self._sessions):
            return f'model {label}: not idle, applies when the session next starts'
        term.close()
        for _ in range(50):
            if not term.alive():
                break
            time.sleep(0.1)
        with self._start_lock:
            if self._terms.get(sid) is term:
                del self._terms[sid]
        try:
            self._start(entry)
        except Exception as e:
            return f'model {label} saved, restart failed: {e}'
        return f'model {label}: restarted'

    # --- page -> python: cross-check (discuss.py)

    def discussion_tools(self):
        """The tools that can take part, with their models ('' = the tool's default) and the
        one the form starts on: Sonnet, agy's medium Flash, Codex's own default."""
        flash = [m for m in self._agy_models if 'flash' in m]
        picks = {'claude': 'sonnet', 'codex': '',
                 'agy': next((m for m in flash if m.endswith('-medium')), flash[0] if flash else '')}
        return [{'tool': t, 'label': discuss.LABELS[t], 'ok': bool(shutil.which(t)), 'models': [''] + models,
                 'pick': picks[t]}
                for t, models in (('claude', MODELS), ('codex', self._codex_models), ('agy', self._agy_models))]

    def discussion_start(self, question, mode, rounds, participants, lead, words=200, final_words=500):
        try:
            return {'id': discuss.start(question, mode, rounds, participants, lead, words, final_words)}
        except (ValueError, KeyError, TypeError) as e:
            return {'error': str(e)}

    def discussion(self, did):
        return discuss.load(did)

    def discussion_tab(self, did, is_open):
        """The page opened or closed a discussion's tab: the session list shows it meanwhile."""
        (self._disc_tabs.add if is_open else self._disc_tabs.discard)(did)

    def discussion_send(self, did, k, tid):
        """Types entry `k` of the discussion (a summary or a conclusion) into tab `tid`
        and submits it, so that session can act on it. Returns None or what went wrong."""
        d, term = discuss.load(did), self._terms.get(tid)
        if not d or not 0 <= int(k) < len(d['entries']):
            return 'no such answer'
        if not term:
            return 'that tab is not running'
        e = d['entries'][int(k)]
        text = (f"Conclusion of a Cross-check ({' + '.join(p['label'] for p in d['participants'])}) "
                f"on this question:\n\n{d['question']}\n\n{e['label']}:\n\n{e['text']}")
        # As one paste (bracketed, so its newlines do not submit), then Enter on its own.
        term.write('\x1b[200~' + text.replace('\r\n', '\n') + '\x1b[201~')
        time.sleep(0.5)
        term.write('\r')
        return None

    def discussion_stop(self, did):
        discuss.stop(did)

    def discussion_set_auto_open(self, did, on):
        discuss.set_auto_open(did, on)

    def discussion_configure(self, did, title, models, lead, words, final_words=None):
        try:
            return discuss.configure(did, title, models, lead, words, final_words)
        except (ValueError, TypeError) as e:
            return str(e)

    def _discussion_rows(self):
        """Session-list rows for the discussions open in a tab or still running, after the sessions."""
        rows = []
        for did in sorted(self._disc_tabs | set(discuss._live)):
            d = discuss.load(did)
            if not d:
                continue
            status = 'busy' if d['running'] else 'idle'
            modified = core.mtime(discuss._path(did))
            rows.append({'sid': 'disc-' + did, 'disc': did, 'pid': '', 'name': d['title'],
                         'short': f"{d['mode']} · " + ' + '.join(p['label'] for p in d['participants']),
                         'status': status, 'color': STATUS_COLORS[status],
                         'tokens': format_tokens(discuss.tokens(d)) if discuss.tokens(d) else '-',
                         'up': format_uptime(datetime.strptime(d['created'], '%Y-%m-%d %H:%M:%S')),
                         'updated': datetime.fromtimestamp(modified).strftime('%Y-%m-%d %H:%M:%S') if modified else '',
                         'listed': True, 'autoOpen': bool(d.get('autoOpen')), 'model': '', 'tool': 'disc', 'models': [],
                         'tab': did in self._disc_tabs, 'headless': False, 'samples': [],
                         # Relax mode's campfire: each participant's tool, and whether its
                         # answer is under way.
                         'people': [{'tool': p['tool'], 'talking': any(e['who'] == i and e['status'] == 'thinking'
                                                                        for e in d['entries'])}
                                    for i, p in enumerate(d['participants'])]})
        return rows

    def discussions(self):
        return discuss.listing()

    def delete_discussion(self, did):
        """History → ✕ on a Cross-check: its file removed for good. Returns None or the error."""
        err = discuss.delete(did)
        if not err:
            self._disc_tabs.discard(did)
        return err

    def discussion_followup(self, did, text):
        return discuss.follow_up(did, text)

    # --- page -> python: tasks

    def task_list(self):
        # Every open task, in priority order - the whole list, not a top 5.
        top, remaining = tasks.display_tasks(TASKS_PATH, count=10 ** 6)
        return {'tasks': [{'text': t['text'], 'description': t['description'], 'due': t['due'] or '',
                           'status': t['status'] or ''} for t in top],
                'remaining': remaining}

    def set_task_due(self, title, due):
        try:
            tasks.set_due(TASKS_PATH, title, due)
            self._start_sync()
            return f'due set to {due}'
        except Exception as e:
            return f'due not saved: {e}'

    def task_history(self):
        """The finished tasks in tasks.md, latest first, then the sheet's Discarded ones."""
        return tasks.finished_tasks(TASKS_PATH) + tasks.discarded_tasks(XLSX_PATH)

    def restore_task(self, title, discarded):
        """A finished or Discarded task back on the list as Pending."""
        try:
            if discarded:
                tasks.restore_discarded(TASKS_PATH, XLSX_PATH, title)
            else:
                tasks.restore_task(TASKS_PATH, title)
            self._start_sync()
            return 'restored as Pending'
        except Exception as e:
            return f'not restored: {e}'

    def set_task_status(self, title, status, result=''):
        try:
            if status == 'Discard':
                # Out of tasks.md, Discarded in the sheet: in the task History, restorable.
                tasks.discard_task(TASKS_PATH, XLSX_PATH, title, result or '')
                self._start_sync()
                return 'task discarded'
            if status == 'Finished':
                # The result under it, then ticked in tasks.md: gone from the list at once,
                # Finished with its Result in the sheet after sync.
                tasks.add_result(TASKS_PATH, title, result or '')
                tasks.set_checked(TASKS_PATH, title)
                self._start_sync()
            else:
                tasks.set_status(XLSX_PATH, title, status)
            return f'status set to {status}'
        except Exception as e:
            return f'status not saved: {e}'

    # --- internals

    def _start(self, entry):
        with self._start_lock:
            self._asleep.discard(entry['id'])
            if entry['id'] not in self._terms:
                term = Term(entry['id'], agent_argv(entry), self._output, self._exited)
                # Started with its first message: its rollout / conversation appears without an Enter.
                if ((is_codex(entry) and not codex_thread(entry) or is_agy(entry) and not agy_conversation(entry))
                        and first_prompt(entry['name'])):
                    term.enters.append(term.started)
                # A new agy tab's conversation is one that did not exist when it started.
                if is_agy(entry) and not agy_conversation(entry):
                    term.before = set(core.agy_conversations())
                self._terms[entry['id']] = term

    def _models_for(self, entry):
        if is_codex(entry):
            return self._codex_models
        return self._agy_models if is_agy(entry) else MODELS

    def _codex_rows(self):
        """Rows shaped like active_sessions()' for this window's running Codex tabs,
        finding a new tab's thread on the way."""
        tabs = [(rank, e, self._terms.get(e['id'])) for rank, e in enumerate(core.agents())]
        tabs = [(rank, e, term) for rank, e, term in tabs if is_codex(e) and term]
        pending = [(e, term) for _, e, term in tabs if not codex_thread(e)]
        found = self._find_threads(pending) if pending else {}
        rows = []
        for rank, e, term in tabs:
            thread = found.get(e['id']) or codex_thread(e)
            path = core.codex_rollout(thread) if thread else ''
            modified = core.mtime(path) if path else 0
            rows.append({'pid': term.proc.pid, 'sid': e['id'], 'name': e['name'],
                         'short': thread[:8] if thread else 'new',
                         'status': core.codex_status(path) if path else 'idle', 'started': term.started,
                         'updated': datetime.fromtimestamp(modified) if modified else None,
                         'transcript': path, 'rank': rank})
        return rows

    def _find_threads(self, pending):
        """Gives each new rollout in WORK_DIR that no agents.json session has yet to the
        pending (entry, term) Codex tab that started just before its thread, saving it
        as the entry's "thread". When two such tabs started together, the rollout goes
        to the one whose latest Enter came just before the file appeared. Returns
        {entry id: thread} for the tabs given one."""
        claimed = {e.get('thread') for e in core.agents()}
        here = os.path.normcase(os.path.normpath(WORK_DIR))
        oldest = min(term.started for _, term in pending).timestamp() - 5
        found = {}
        for path in core.codex_rollouts():
            if core.mtime(path) < oldest:
                continue
            self._seen.setdefault(path, datetime.now())
            # A file this new may not have its first line yet, so only a read meta is kept.
            meta = self._metas.get(path) or core.rollout_meta(path)
            if not meta:
                continue
            self._metas[path] = meta
            if not meta['started'] or meta['id'] in claimed:
                continue
            if os.path.normcase(os.path.normpath(meta['cwd'])) != here:
                continue
            fits = [(e, term) for e, term in pending
                    if THREAD_MATCH[0] <= meta['started'] - term.started <= THREAD_MATCH[1]]
            if len(fits) > 1:
                seen = self._seen[path]
                # A copy: the page's thread appends to enters while this one reads.
                typed = [(max(t for t in list(term.enters) if t <= seen), e, term) for e, term in fits
                         if any(t <= seen for t in list(term.enters))]
                fits = [max(typed, key=lambda x: x[0])[1:]] if typed else []
            if not fits:
                continue
            e, term = fits[0]
            core.set_field(e['id'], 'thread', meta['id'])
            found[e['id']] = meta['id']
            claimed.add(meta['id'])
            pending = [p for p in pending if p[0]['id'] != e['id']]
            if not pending:
                break
        return found

    def _agy_rows(self):
        """Rows shaped like active_sessions()' for this window's running Antigravity
        tabs, finding a new tab's conversation on the way."""
        tabs = [(rank, e, self._terms.get(e['id'])) for rank, e in enumerate(core.agents())]
        tabs = [(rank, e, term) for rank, e, term in tabs if is_agy(e) and term]
        pending = [(e, term) for _, e, term in tabs if not agy_conversation(e)]
        found = self._find_conversations(pending) if pending else {}
        rows = []
        for rank, e, term in tabs:
            cid = found.get(e['id']) or agy_conversation(e)
            path = core.agy_conversation(cid)
            modified = max(core.mtime(path), core.mtime(path + '-wal')) if path else 0
            rows.append({'pid': term.proc.pid, 'sid': e['id'], 'name': e['name'],
                         'short': cid[:8] if cid else 'new',
                         'status': core.agy_status(path) if path else 'idle', 'started': term.started,
                         'updated': datetime.fromtimestamp(modified) if modified else None,
                         'transcript': path, 'rank': rank})
        return rows

    def _find_conversations(self, pending):
        """Gives each new conversation in WORK_DIR that no agents.json session has yet to
        a pending (entry, term) Antigravity tab started before it, saving it as the
        entry's "conversation". agy makes the conversation at the first message, so
        when several such tabs wait, it goes to the one whose latest Enter came just
        before the file appeared. Returns {entry id: conversation} for the tabs given one."""
        claimed = {e.get('conversation') for e in core.agents()}
        here = os.path.normcase(os.path.normpath(WORK_DIR))
        oldest = min(term.started for _, term in pending).timestamp() - 5
        found = {}
        for path in core.agy_conversations():
            cid = os.path.basename(path)[:-len('.db')]
            if cid in claimed or core.mtime(path) < oldest:     # older than every pending tab
                continue
            seen = self._seen.setdefault(path, datetime.now())
            if here not in {os.path.normcase(os.path.normpath(w)) for w in core.agy_workspaces(cid)}:
                continue
            typed = [(max(t for t in list(term.enters) if t <= seen), e, term) for e, term in pending
                     if path not in term.before and any(t <= seen for t in list(term.enters))]
            if not typed:
                continue
            e, term = max(typed, key=lambda x: x[0])[1:]
            core.set_field(e['id'], 'conversation', cid)
            found[e['id']] = cid
            claimed.add(cid)
            pending = [p for p in pending if p[0]['id'] != e['id']]
            if not pending:
                break
        return found

    def _wait_idle(self, sid, timeout=90):
        """True once the session is registered and idle at its prompt."""
        if '--shell' in sys.argv:
            time.sleep(1)
            return True
        end = time.time() + timeout
        while time.time() < end:
            if any(s['sid'] == sid and s['status'] == 'idle' for s in active_sessions()):
                time.sleep(1)       # let the prompt finish drawing before typing into it
                return True
            time.sleep(1)
        return False

    def _start_sync(self):
        kw = {} if WINDOWS else {'start_new_session': True}
        subprocess.Popen([sys.executable, TASKS_SCRIPT, 'sync'], stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, **kw)

    def _js(self, code):
        try:
            self._window.evaluate_js(code)
        except Exception:
            pass
        # The remote desktop page runs the same, except the terminals' output (it reads that
        # with _remote_out) and dropped files (paths on this computer).
        if not code.startswith(('amc.output(', 'amc.dropFiles(')):
            with self._out_lock:
                self._mirror_n += 1
                self._mirror.append((self._mirror_n, code))

    def _remote_poll(self, since, offsets):
        """For the remote desktop page: what _js ran after number `since` (gap=True when
        some of it is gone, so the page reloads), and each terminal's output after its offset."""
        with self._out_lock:
            codes = [c for n, c in self._mirror if n > since]
            first = self._mirror[0][0] if self._mirror else self._mirror_n + 1
            n = self._mirror_n
        return {'n': n, 'codes': codes, 'gap': 0 <= since < first - 1,
                'out': {tid: self._remote_out(tid, int(off)) for tid, off in offsets.items()}}

    def _output(self, tid, data):
        with self._out_lock:
            self._out[tid] = self._out.get(tid, '') + data
            h = self._hist.setdefault(tid, {'buf': '', 'end': 0})
            h['buf'] = (h['buf'] + data)[-HISTORY:]
            h['end'] += len(data)

    # --- phone page (remote.py) -> python

    def _remote_tabs(self):
        status = {s['sid']: s['status'] for s in self._sessions}
        return [{'id': e['id'], 'name': e['name'], 'tool': e.get('tool') or 'claude',
                 'running': e['id'] in self._terms, 'asleep': e['id'] in self._asleep,
                 'status': 'hibernating' if e['id'] in self._asleep else status.get(e['id'], '')}
                for e in core.agents()]

    def _remote_out(self, tid, since):
        """The tab's output after `since` (a count of characters), or all that is kept with
        reset=True when `since` is older than that. size is the terminal's cols and rows."""
        term = self._terms.get(tid)
        with self._out_lock:
            h = self._hist.get(tid) or {'buf': '', 'end': 0}
            start = h['end'] - len(h['buf'])
            if start <= since <= h['end']:
                data, reset = h['buf'][since - start:], False
            else:
                data, reset = h['buf'], True
            end = h['end']
        return {'data': data, 'end': end, 'reset': reset, 'running': bool(term),
                'size': term.size if term else None}

    def _remote_chat(self, tid, since):
        """The conversation without tool calls or thinking: the latest messages when there are
        more than `since`, else none. chat=False for Antigravity, whose conversations are
        binary, so the page shows its terminal."""
        entry = next((e for e in core.agents() if e['id'] == tid), None) or {}
        if is_agy(entry):
            return {'chat': False, 'pins': self.pins().get(tid) or []}
        if is_codex(entry):
            thread = codex_thread(entry)
            path, parse = core.codex_rollout(thread) if thread else '', remote.codex_message
        else:
            path, parse = core.transcript_path(tid), remote.claude_message
        msgs = remote.chat(path, parse) if path else []
        status = next((s['status'] for s in self._sessions if s['sid'] == tid), '')
        return {'chat': True, 'total': len(msgs), 'status': status,
                'asking': '' if is_codex(entry) else remote.asking(tid, path),
                'pins': self.pins().get(tid) or [],
                'messages': msgs[-remote.CHAT_MAX:] if len(msgs) != since else []}

    def _remote_usage(self):
        """Each tool's limits in percent used, as the usage panel shows them:
        [{'tool', 'limits': [{'caption', 'pct'}]}], a tool left out until it has numbers."""
        u, out = self._usage, []
        if u['snap'] and shutil.which('claude'):
            out.append({'tool': 'Claude', 'limits': [{'caption': p['caption'], 'pct': round(p['frac'] * 100)}
                                                     for p in self._claude_usage()['pies']]})
        cx = u['codex']
        if cx and cx['windows']:
            out.append({'tool': 'Codex', 'limits': [{'caption': window_caption(w['minutes']), 'pct': round(w['used'])}
                                                    for w in cx['windows']]})
        if u['agy'] and any(is_agy(e) for e in core.agents()):
            out.append({'tool': 'Antigravity', 'limits': [{'caption': g['group'].replace(' AND ', '/'), 'pct': round(g['used'])}
                                                          for g in u['agy']]})
        return [t for t in out if t['limits']]

    def _remote_open(self, tid):
        """Starts a closed tab, as the desktop's History does. Returns None or what went wrong."""
        err = self.open_tab(tid)
        if not err:
            self._js('amc.syncTabs()')
        return err

    def _remote_new(self, name, tool, replace):
        """The phone's +: a new session, its tab in this window too."""
        res = self.new_session(name, tool, replace)
        if res.get('id'):
            self._js('amc.syncTabs()')
        return res

    def _remote_task(self, change, *args):
        """The phone's task panel: a change to a task (what it says back is the note under
        the list), shown in this window's list at once too."""
        note = change(*args)
        self._js('refreshTasks()')
        return note

    def _remote_send(self, tid, text):
        entry = next((e for e in core.agents() if e['id'] == tid), None)
        return self.send(entry['name'], text) if entry else 'no such session'

    def _remote_key(self, tid, data):
        term = self._terms.get(tid)
        if not term:
            return 'not running'
        term.write(data)
        return None

    def _exited(self, tid, term):
        if self._terms.get(tid) is term:
            del self._terms[tid]
        if tid in self._asleep:
            self._output(tid, '\r\n\x1b[35m[hibernating after 30 minutes idle, to free its memory: '
                              'click here or its tab to wake it, in the same conversation]\x1b[0m\r\n')
        else:
            self._output(tid, '\r\n\x1b[33m[process ended]\x1b[0m\r\n')
        self._js('amc.syncTabs()')

    def _flush_loop(self):
        # Output is batched every 15 ms: one evaluate_js per burst, not per read.
        while True:
            time.sleep(0.015)
            with self._out_lock:
                pending, self._out = self._out, {}
            for tid, data in pending.items():
                self._js(f'amc.output({json.dumps(tid)}, {json.dumps(data)})')

    def _activity_loop(self):
        """One sample a second: bytes each session appended to its transcript."""
        while True:
            # Both lists come in agents.json order (rank); sorted() keeps the rest as they are.
            self._sessions = sorted(active_sessions() + self._codex_rows() + self._agy_rows(),
                                    key=lambda s: s['rank'])
            for s in self._sessions:
                sid = s['sid']
                if not sid:
                    continue
                if 'transcript' in s:              # a Codex / agy tab: its rollout / conversation, once it has one
                    self._transcripts[sid] = s['transcript']
                elif not self._transcripts.get(sid):
                    self._transcripts[sid] = transcript_path(sid)
                try:
                    length = os.path.getsize(self._transcripts[sid]) if self._transcripts[sid] else 0
                except OSError:
                    length = 0
                # First sighting has no previous length, so its delta is zero rather than the whole file.
                prev = self._last_len.get(sid, length)
                self._last_len[sid] = length
                self._samples.setdefault(sid, deque(maxlen=ACTIVITY_WINDOW)).append(max(0, length - prev))
            time.sleep(1)

    def _usage_loop(self):
        """The scans and the account fetch can take seconds, so they run here."""
        u = self._usage
        scanner = os.path.join(HERE, 'scan-usage.py')
        while True:
            now = datetime.now()
            # The weekly total reads up to seven days of transcripts, so only every 5 min.
            if not u['week_at'] or (now - u['week_at']).total_seconds() >= 300:
                week_file = os.path.join(HERE, 'week-usage.json')
                day = self._config.get('weekResetWeekday', 4)
                hour = self._config.get('weekResetHour', 21)
                subprocess.run([sys.executable, scanner, '--week', week_file, str(day), str(hour)],
                               capture_output=True)
                u['week'] = load_json(week_file) or u['week']
                u['week_at'] = now
            # Account-wide limits once a minute; a failed fetch keeps the last reading.
            if not u['account_at'] or (now - u['account_at']).total_seconds() >= 60:
                try:
                    u['account'], u['account_error'] = account_usage(), None
                except Exception as e:
                    u['account_error'] = str(e)
                u['account_at'] = now
            try:
                out = subprocess.run([sys.executable, scanner], capture_output=True, text=True).stdout
                u['snap'], u['fetched'], u['failed'] = json.loads(out), datetime.now(), False
            except (OSError, ValueError):
                u['failed'] = True
            # Codex: the limits its latest turn here wrote, and the models its picker lists.
            u['codex'] = core.codex_rate_limits()
            self._codex_models = core.codex_models()
            # agy asks its server for the list, so only every 10 minutes.
            if not self._agy_models_at or (now - self._agy_models_at).total_seconds() >= 600:
                self._agy_models = agy_hidden('models') or self._agy_models
                self._agy_models_at = now
            time.sleep(15)

    def _agy_usage_loop(self):
        """agy's limits every 10 minutes, while agents.json has an agy session. A hidden
        agy takes about 10 seconds, so it runs here, not in _usage_loop. A failed read
        keeps the last one."""
        while True:
            if any(is_agy(e) for e in core.agents()) and '--shell' not in sys.argv:
                try:
                    groups = agy_hidden('usage')
                except Exception:
                    groups = None
                if groups:
                    self._usage['agy'], self._usage['agy_at'] = groups, datetime.now()
                time.sleep(600)
            else:
                time.sleep(15)

    def _hibernate_loop(self):
        """Every 30 s: a tab's session idle for HIBERNATE_AFTER (no turn running, not waiting
        on a question, nothing typed in) has its process ended; the tab stays, hibernating,
        and a click on it starts the same conversation again (open_tab). A new Codex or agy
        tab whose conversation is not found yet would start afresh, so it is left running; so is
        one ticked Keep awake, and one with a command still running in the background."""
        while True:
            time.sleep(30)
            now = time.time()
            status = {s['sid']: s['status'] for s in self._sessions}
            entries = {e['id']: e for e in core.agents()}
            for sid, term in list(self._terms.items()):
                entry = entries.get(sid)
                if not entry or status.get(sid) != 'idle':
                    self._idle_since.pop(sid, None)
                    continue
                since = max(self._idle_since.setdefault(sid, now), term.typed, term.started.timestamp())
                if now - since < HIBERNATE_AFTER:
                    continue
                if is_codex(entry) and not codex_thread(entry) or is_agy(entry) and not agy_conversation(entry):
                    continue
                # Keep awake (right-click menu): a session running a /loop or a reminder.
                if entry.get('keepAwake'):
                    continue
                # A command it left running in the background (started a minute or more after
                # the tab, so not the launcher or an MCP server from its start).
                if started_since(term.proc.pid, term.started.timestamp() + 60):
                    continue
                self._idle_since.pop(sid, None)
                self._asleep.add(sid)
                term.close()

    def _inbox_loop(self):
        """Every second: a message amc_send.py left in INBOX ({"to", "text", "pid"}) is typed
        into the tab named "to" by send(), which first wakes a hibernating tab (or opens one
        not running), so a session can reach one SendMessage cannot see. Each message is sent
        on its own thread, and what went wrong (or null) is written to <name>.done for
        amc_send.py to print."""
        os.makedirs(INBOX, exist_ok=True)
        seen = set()
        while True:
            time.sleep(1)
            try:
                names = [n for n in os.listdir(INBOX) if n.endswith('.json') and n not in seen]
            except OSError:
                continue
            for name in names:
                seen.add(name)
                threading.Thread(target=self._deliver, args=(os.path.join(INBOX, name),), daemon=True).start()

    def _deliver(self, path):
        try:
            with open(path, encoding='utf-8') as f:
                msg = json.load(f)
            to, text = str(msg.get('to', '')), str(msg.get('text', '')).strip()
            sender = self._tab_of(int(msg.get('pid') or 0))
            if not text:
                err = 'empty message'
            elif msg.get('bt'):
                err = self._bt_send(to, text, sender)
            elif sender and sender == to:
                err = 'that is this session'
            else:
                err = self.send(to, f"[message from {sender or 'another session'} via amc_send] {text}")
        except (OSError, ValueError, TypeError) as e:
            err = f'bad message: {e}'
        try:
            with open(path[:-len('.json')] + '.done', 'w', encoding='utf-8') as f:
                json.dump({'error': err}, f)
            os.remove(path)
        except OSError:
            pass

    def _bt_send(self, to, text, sender):
        """peer_send.py: the message to the other computer's AMC, over Tailscale when ⚙ → Remote
        Access → Other computer is set, else (or when that one cannot be reached) over
        Bluetooth (bt_link)."""
        msg = {'to': to, 'text': text, 'from': sender or 'a session', 'device': socket.gethostname()}
        device, _, tab = to.partition('/')
        member = self.groups.address_of(device) if tab else None
        if member:
            return self._net_send({**msg, 'to': tab}, *member)[0]
        bt = self._config.get('bluetooth') or {}
        failed = None
        if (self._config.get('peer') or {}).get('address'):
            err, reached = self._net_send(msg)
            if reached or not bt.get('peer'):
                return err
            failed = err
        if not bt.get('peer'):
            return 'no other computer set: ⚙ → Remote Access → Other computer'
        err = bt_link.ask(bt['peer'], msg, bt_link.peer_channel(bt))
        return f'{failed}; {err}' if failed and err else err

    def _net_send(self, msg, address=None, key=None):
        """The message over Tailscale to the other AMC's phone page server (remote.py,
        /api/peer-message, or with a group's key /api/group/message): (what went wrong or None,
        whether the other AMC was reached)."""
        conf = {'address': address} if address else self._config['peer']
        tab = f"{msg['from']} → {msg['to']}"
        err, device, reached = None, None, False
        target = conf['address']
        bt_link._move('out', 1, target)
        try:
            conn = http.client.HTTPConnection(conf['address'], int(conf.get('port') or remote.PORT), timeout=10)
            conn.connect()                      # 10 s for an AMC that is off or out of Tailscale
            conn.sock.settimeout(bt_link.WAIT)  # then as long as Bluetooth waits for the tab
            if key:
                conn.request('POST', '/api/group/message', json.dumps(msg).encode('utf-8'),
                             {'Content-Type': 'application/json', 'X-AMC-Group-Key': key})
            else:
                conn.request('POST', '/api/peer-message', json.dumps(msg).encode('utf-8'),
                             {'Content-Type': 'application/json', 'X-AMC-Token': conf.get('token', '')})
            r = conn.getresponse()
            if r.status == 403 and key:
                err = "Tailscale: that computer's AMC does not have this one in the group (any more)"
            elif r.status == 403:
                err = "Tailscale: the other computer's AMC refused the token: paste its token again in ⚙ → Remote Access → Other computer"
            elif r.status == 404:
                err = "Tailscale: the other computer's AMC is older than this way of messaging: update it"
            elif r.status != 200:
                err = f'Tailscale: HTTP {r.status}'
            else:
                answer = json.loads(r.read() or b'{}')
                err, device, reached = answer.get('error'), answer.get('device'), True
            conn.close()
        except (OSError, ValueError) as e:
            err = f"Tailscale: {e} (is the other computer on, with AMC running and remote access on?)"
        finally:
            bt_link._move('out', -1, target)
        bt_link._note('out', tab, err, device, 'Tailscale', target)
        return err, reached

    def _bt_deliver(self, msg):
        return self._peer_deliver(msg, 'Bluetooth')

    def _peer_deliver(self, msg, via, group=False, addr=None):
        """A message from the other computer's AMC (over Bluetooth or Tailscale), typed into the
        tab it names, headed with who sent it and the command to answer it with."""
        to, text = str(msg.get('to', '')), str(msg.get('text', '')).strip()
        if not text:
            return 'empty message'
        sender, device = str(msg.get('from') or 'a session'), str(msg.get('device') or 'the other computer')
        reply = f'python "{os.path.join(HERE, "peer_send.py")}" "{device + "/" if group else ""}{sender}" "<answer>"'
        if via == 'Bluetooth':                  # bt_link counts and notes its own
            return self.send(to, f'[message from {sender} on {device} via peer_send ({via}); answer with: {reply}] {text}')
        bt_link._move('in', 1, addr)
        try:
            err = self.send(to, f'[message from {sender} on {device} via peer_send ({via}); answer with: {reply}] {text}')
        finally:
            bt_link._move('in', -1, addr)
        bt_link._note('in', f'{sender} → {to}', err, device, 'Tailscale', addr)
        return err

    def _bt_listen(self):
        """Listens for the other computer's AMC, when hud-config.json names it."""
        conf = self._config.get('bluetooth') or {}
        if not conf.get('peer') or '--shell' in sys.argv:
            return
        try:
            bt_link.serve(conf['peer'], self._bt_deliver, conf.get('channel', bt_link.CHANNEL))
            self._bt_listening = True
        except OSError as e:
            self._bt_listening = str(e)
            print(f'bluetooth: cannot listen: {e}', file=sys.stderr, flush=True)

    def _bt_view(self):
        """The links above Tasks, one row for each other computer: the one in use (Tailscale or
        Bluetooth, as set in ⚙ → Remote Access) and each member of this computer's groups. Each
        row: its name, whether this AMC listens for it, how its latest message went, an arrow
        while one is on its way, and its latest messages, newest first. None with no other
        computer at all."""
        conf = self._config.get('bluetooth') or {}
        net = (self._config.get('peer') or {}).get('address')
        remote_on = getattr(self, '_remote_on', False)
        events = list(bt_link.events)
        now = time.time()

        def row(name, addrs, via_first, listening, extra, own=lambda e: False):
            mine = [e for e in events if (e.get('addr') in addrs) or own(e)]
            recent = lambda way: any(bt_link.moving_to.get((way, a), 0) > 0 for a in addrs if a) or any(
                e['way'] == way and now - e['at'] < 3 for e in mine)
            return {'name': name, 'via': mine[-1]['via'] if mine else via_first,
                    'sending': recent('out'), 'receiving': recent('in'),
                    'listening': listening is True,
                    'listenError': listening if isinstance(listening, str) else None,
                    'events': [{**e, 'at': datetime.fromtimestamp(e['at']).strftime('%H:%M:%S')} for e in reversed(mine)],
                    **extra}

        rows, taken = [], set()
        if conf.get('peer') or net:
            listening = getattr(self, '_bt_listening', None) if conf.get('peer') else (
                True if remote_on else 'remote access is off')
            names = {p['address']: p.get('name') for p in self._peers()}
            r = row(bt_link.peer_name['name'] or names.get(net) or net or conf.get('peer'), {net},
                    'Tailscale' if net else 'Bluetooth', listening,
                    {'address': net, 'peer': conf.get('peer'), 'channel': conf.get('channel', bt_link.CHANNEL),
                     'peerChannel': bt_link.peer_channel(conf)},
                    own=lambda e: e.get('addr') is None)
            if bt_link.moving['out'] or bt_link.moving['in']:
                # Bluetooth's own counts have no address: they are the one in use's.
                r['sending'] = r['sending'] or bt_link.moving['out'] > sum(v for (w, _), v in bt_link.moving_to.items() if w == 'out')
                r['receiving'] = r['receiving'] or bt_link.moving['in'] > sum(v for (w, _), v in bt_link.moving_to.items() if w == 'in')
            rows.append(r)
            taken.add(net)
        if self._config.get('groups'):
            mine = self.groups.me()['address']
            for g in self.groups.all():
                for m in g['members']:
                    if m['address'] == mine:
                        continue
                    if m['address'] in taken:
                        for r in rows:
                            if r.get('address') == m['address']:
                                r.setdefault('groups', []).append(g['name'])
                        continue
                    taken.add(m['address'])
                    rows.append(row(m['name'], {m['address']}, 'Tailscale',
                                    True if remote_on else 'remote access is off',
                                    {'address': m['address'], 'groups': [g['name']]}))
        if not rows:
            return None
        return {'host': socket.gethostname(), 'rows': rows}

    def _tab_of(self, pid):
        """The name of the tab whose process `pid` runs under, or None."""
        names = {e['id']: e['name'] for e in core.agents()}
        tabs = {term.proc.pid: names.get(sid) for sid, term in list(self._terms.items())}
        procs = processes()
        for _ in range(50):
            if pid in tabs:
                return tabs[pid]
            if pid not in procs:
                return None
            pid = procs[pid][0]
        return None

    def _usage_view(self):
        """The usage panel, one section per tool: Claude's, Codex's when it has written
        its limits, and Antigravity's when agents.json has an agy session."""
        u, snap = self._usage, self._usage['snap']
        # No Claude Code here: no Claude section (its numbers and pies), and nothing to wait for.
        has_claude = bool(shutil.which('claude'))
        if has_claude and not snap:
            return {'message': 'USAGE  scanning...' if not u['failed'] else 'USAGE  scanner unavailable (needs python3)'}
        agy = self._agy_view() if any(is_agy(e) for e in core.agents()) else None
        return {'claude': self._claude_usage() if has_claude else None, 'codex': self._codex_usage(), 'agy': agy}

    def _claude_usage(self):
        u, snap = self._usage, self._usage['snap']
        block, acct = snap['block'], u['account']
        headline = f"tokens · {block['requests']} req"
        # Reset time from the account when known: the block the account is in is what counts.
        if acct and acct['five_hour_reset']:
            left = format_remaining(max(0, (acct['five_hour_reset'] - datetime.now()).total_seconds()))
            headline += f" · resets {acct['five_hour_reset']:%H:%M} · {left} left"
        elif snap.get('blockEnd'):
            to = datetime.fromisoformat(snap['blockEnd'])
            headline += f" · resets {to:%H:%M} · {format_remaining(snap['blockSecondsLeft'] or 0)} left"
        else:
            headline += ' · no block running'
        # The weekly reset: the account's, otherwise the day and hour in hud-config.json.
        week_reset = acct and acct.get('week_reset')
        if not week_reset:
            day = self._config.get('weekResetWeekday', 4)
            hour = self._config.get('weekResetHour', 21)
            week_reset = datetime.now().replace(hour=hour, minute=0, second=0, microsecond=0)
            week_reset += timedelta(days=(day - week_reset.weekday()) % 7)
            if week_reset <= datetime.now():
                week_reset += timedelta(days=7)
        left = format_remaining((week_reset - datetime.now()).total_seconds())
        # The account's own percentages when they could be fetched, otherwise this
        # machine's spend against the caps in hud-config.json.
        cap5h = float(self._config.get('costCap5h') or 0)
        cap_week = float(self._config.get('costCapWeek') or 0)
        pies = []
        if acct:
            pies = [('5H', acct['five_hour'] / 100), ('WEEK', acct['week'] / 100)]
        elif cap5h > 0:
            used5h = snap.get('blockCost')
            used5h = block['total'] if used5h is None else used5h
            week = u['week'] or {}
            used_wk = week.get('cost', week.get('total', 0)) or 0
            pies = [('5H', used5h / cap5h), ('WEEK', used_wk / cap_week if cap_week > 0 else -1)]
        # Only the biggest few models fit on one line; the rest are counted.
        models = sorted(snap.get('byModel', {}).items(), key=lambda kv: kv[1], reverse=True)
        parts = [f"{re.sub('^claude-', '', m)} {format_tokens(v)}" for m, v in models[:3]]
        if len(models) > 3:
            parts.append(f'+{len(models) - 3} more')
        week_total = format_tokens(u['week']['total']) if u['week'] else '...'
        return {'total': format_tokens(block['total']), 'headline': headline,
                'detail': (f"new input {format_tokens(block['input'])} · output {format_tokens(block['output'])} · "
                           f"cache write {format_tokens(block['cacheCreate'])} · "
                           f"cache read {format_tokens(block['cacheRead'])}"),
                'week': f"{format_tokens(snap['today']['total'])} tokens / {week_total} tokens",
                'week_reset': f"week resets {week_reset:%a %m-%d %H:%M} · {left} left",
                'models': ' · '.join(parts),
                'pies': [{'caption': c, 'frac': f} for c, f in pies if f >= 0]}

    def _agy_view(self):
        """agy's weekly limit per model group ({'groups': []} until the first read)."""
        groups = [limit_row(g['group'].replace(' AND ', '/'), g['used'], g['reset']) for g in self._usage['agy'] or []]
        at = self._usage['agy_at']
        return {'groups': groups, 'at': f'{at:%H:%M}' if at else ''}

    def _codex_usage(self):
        """Codex's limit windows, named by length (the free plan has one, 30D), or None."""
        cx = self._usage['codex']
        if not cx or not cx['windows']:
            return None
        windows = [limit_row(window_caption(w['minutes']), w['used'], w['reset']) for w in cx['windows']]
        return {'plan': cx['plan'], 'windows': windows}

    def _on_drop(self, event):
        # pywebview adds each dropped file's full path; the page only sees the names.
        files = (event.get('dataTransfer') or {}).get('files') or []
        paths = [f['pywebviewFullPath'] for f in files if f.get('pywebviewFullPath')]
        if paths:
            self._js(f'amc.dropFiles({json.dumps(paths)})')

    def _loaded(self):
        # Every load of the page, the first and any after its web process ended (crashed: a
        # blank window on Linux, a reload on Windows): the drop hook again, and from the second
        # on, each terminal's kept output, since the new page's terminals start empty.
        self._window.dom.get_element('#terms').events.drop += DOMEventHandler(self._on_drop, True)
        if self._drop_hooked:
            self._refill()
        else:
            self._drop_hooked = True
            if not WINDOWS:
                self._reload_when_ended()

    def _refill(self):
        with self._out_lock:
            kept = {tid: h['buf'] for tid, h in self._hist.items() if tid in self._terms}
            self._out = {}                  # in the kept output already
        for tid, data in kept.items():
            self._js(f'amc.output({json.dumps(tid)}, {json.dumps(data)})')

    def _reload_when_ended(self):
        """Linux: WebKitGTK leaves the window blank when the page's web process ends (crashes,
        or runs out of memory); load the page again instead (_loaded then refills it)."""
        from gi.repository import GLib
        from webview.platforms.gtk import BrowserView
        view = BrowserView.instances[self._window.uid].webview

        def ended(v, reason):
            print(f'page: its web process ended ({reason.value_nick}), loading it again',
                  file=sys.stderr, flush=True)
            GLib.timeout_add(1000, lambda: v.reload() and False)

        GLib.idle_add(lambda: view.connect('web-process-terminated', ended) and False)

    def _set_icon(self):
        """Windows: the window and its taskbar button get the desktop shortcut's
        icon instead of python's."""
        import ctypes
        user32 = ctypes.windll.user32
        user32.LoadImageW.restype = ctypes.c_void_p
        user32.SendMessageW.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_void_p, ctypes.c_void_p]
        hwnd = self._window.native.Handle.ToInt64()
        ico = os.path.join(HERE, 'mission-control.ico')
        for which, size in ((0, 16), (1, 32)):          # ICON_SMALL, ICON_BIG
            h = user32.LoadImageW(None, ico, 1, size, size, 0x10)   # IMAGE_ICON, LR_LOADFROMFILE
            if h:
                user32.SendMessageW(hwnd, 0x80, which, h)            # WM_SETICON
        try:
            self._set_relaunch(hwnd, ico)
        except Exception as e:
            print(f'taskbar pin: could not set the relaunch properties: {e!r}', file=sys.stderr, flush=True)

    @staticmethod
    def _set_relaunch(hwnd, ico):
        """Windows: what a taskbar pin of this window runs and shows. Without these, Windows
        pins the process itself (pythonw.exe), with python's icon. The window's property
        store gets System.AppUserModel.RelaunchCommand (the launcher), RelaunchIconResource,
        RelaunchDisplayNameResource and the same ID the process has (main())."""
        import ctypes
        import uuid as _uuid

        class GUID(ctypes.Structure):
            _fields_ = [('d1', ctypes.c_ulong), ('d2', ctypes.c_ushort), ('d3', ctypes.c_ushort),
                        ('d4', ctypes.c_ubyte * 8)]

        def guid(text):
            u, g = _uuid.UUID(text), GUID()
            g.d1, g.d2, g.d3 = u.fields[0], u.fields[1], u.fields[2]
            g.d4[:] = list(u.bytes[8:])
            return g

        class PROPERTYKEY(ctypes.Structure):
            _fields_ = [('fmtid', GUID), ('pid', ctypes.c_ulong)]

        class PROPVARIANT(ctypes.Structure):     # 24 bytes on 64-bit: vt, 3 reserved, the union
            _fields_ = [('vt', ctypes.c_ushort), ('r1', ctypes.c_ushort), ('r2', ctypes.c_ushort),
                        ('r3', ctypes.c_ushort), ('p', ctypes.c_void_p), ('p2', ctypes.c_void_p)]

        shell32 = ctypes.windll.shell32
        store = ctypes.c_void_p()
        iid = guid('886D8EEB-8CF2-4446-8D02-CDBA1DBDCF99')          # IID_IPropertyStore
        hr = shell32.SHGetPropertyStoreForWindow(ctypes.c_void_p(hwnd), ctypes.byref(iid), ctypes.byref(store))
        if hr != 0 or not store:
            raise OSError(f'SHGetPropertyStoreForWindow: {hr & 0xFFFFFFFF:#x}')
        vtbl = ctypes.cast(store, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
        release = ctypes.WINFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)(vtbl[2])
        set_value = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.POINTER(PROPERTYKEY),
                                       ctypes.POINTER(PROPVARIANT))(vtbl[6])
        commit = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p)(vtbl[7])
        launcher = os.path.join(LAUNCHER_DIR, 'launch-agents.ps1')
        values = [(2, f'powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "{launcher}"'),
                  (3, f'{ico},0'),                       # RelaunchIconResource
                  (4, 'Agent Mission Control'),          # RelaunchDisplayNameResource
                  (5, APP_ID)]                           # ID, set last
        keep = []
        try:
            for pid, text in values:
                key = PROPERTYKEY(guid('9F4C2855-9F79-4B39-A8D0-E1D42DE1D5F3'), pid)
                buf = ctypes.create_unicode_buffer(text)
                keep.append(buf)
                pv = PROPVARIANT(vt=31, p=ctypes.cast(buf, ctypes.c_void_p).value)   # VT_LPWSTR
                hr = set_value(store, ctypes.byref(key), ctypes.byref(pv))
                if hr != 0:
                    raise OSError(f'SetValue {pid}: {hr & 0xFFFFFFFF:#x}')
            commit(store)
        finally:
            release(store)

    def _close_all(self):
        for t in list(self._terms.values()):
            t.close()


def main():
    if arg_value('--agents'):
        core.AGENTS_PATH = os.path.abspath(arg_value('--agents'))
    if not WINDOWS:
        from single_instance import replace_previous
        replace_previous('mission-control-web')
    own_console()                       # before any pty: see own_console
    api = Api()
    # The browser cache outlives the window (private_mode=False), so the latest modified
    # time of the page and relax.js in its URL makes either load fresh when edited.
    page = os.path.join(HERE, 'web', 'index.html')
    version = int(max(os.path.getmtime(page), os.path.getmtime(os.path.join(HERE, 'web', 'relax.js'))))
    window = webview.create_window('Agent Mission Control', f'{page}?v={version}',
                                   js_api=api, width=1880, height=1000, min_size=(1100, 600),
                                   maximized=True, background_color='#060a06')
    api._window = window
    window.events.closed += api._close_all
    window.events.loaded += api._loaded         # files dropped on the terminals
    if WINDOWS:
        # Its own taskbar button, not grouped under python, showing _set_icon's icon.
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_ID)
        window.events.shown += api._set_icon
    else:
        # Taskbar icon: the same one as the desktop shortcut, not python's.
        import gi
        gi.require_version('Gtk', '3.0')
        from gi.repository import Gtk
        Gtk.Window.set_default_icon_from_file(os.path.join(HERE, 'mission-control.svg'))
    webview.start(private_mode=False)      # keeps the page's saved column widths


if __name__ == '__main__':
    main()
