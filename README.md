# Agent Mission Control

Tools for running several Claude Code sessions side by side on Windows and Linux.

[繁體中文說明在下方](#agent-mission-control繁體中文)

| Folder | What it does |
|---|---|
| `Agents Launcher` | Starts the Agent Mission Control window, which opens your Claude Code sessions as tabs inside it, each resuming a fixed session. |
| `Session HUD` | The Agent Mission Control window (`amc_web.py`): task list, live sessions with 60-second activity, 5-hour / weekly token usage, and a terminal tab per session. |
| `Task Manager` | Task list (`tasks.md`) and task history (`TaskDatabase.xlsx`), plus an optional weekday 09:30 reminder popup. |

Windows and Linux are kept on one branch, `master`: each platform's files sit side by
side in the same folders (see [Linux](#linux)), so there is no separate Linux branch.

## Versions

| Tag | What it is |
|---|---|
| `v5.8.1` (current) | `v5.8.0` plus a fix: ⚙ → *Update* no longer stops at "Aborting" when a file here is in the new version's way; it is moved to `.update-backup/` (issue #7). See `CHANGELOG.md`. |
| `v5.8.0` | `v5.7.0` plus ⚙ → Show for each part of the page: Tasks, Connection, Session Monitor and Sessions, the menu staying open while you switch them. See `CHANGELOG.md`. |
| `v5.7.0` | `v5.6.0` plus ⚙ → Remote Access as an overview with a page for each part, menus that scroll, and the link above Tasks folded into one line, a double-click on a computer opening its remote desktop. See `CHANGELOG.md`. |
| `v5.6.0` | `v5.5.0` plus groups of computers (⚙ → Remote Access → Groups: invite, Allow / Deny, `peer_send.py "<computer>/<tab>"`), a link row above Tasks for each computer, and on Windows 11 no agy window (issue #6, through `conhost.exe`). See `CHANGELOG.md`. |
| `v5.5.0` | `v5.4.1` plus ⚙ → Remote Access keeping each linked computer (Tailscale and Bluetooth), named, with *Use* and *Forget*, so a computer's address and token are entered once; `bt_send.py` is now `peer_send.py` (the old name still works). See `CHANGELOG.md`. |
| `v5.4.1` | `v5.4.0` plus, on Windows, no agy window flashing up: AMC's agy calls run on a desktop that is never shown (issue #6). See `CHANGELOG.md`. |
| `v5.4.0` | `v5.3.0` plus a download button on the remote desktop (a file, or a folder as a zip, picked from that computer's folders, sorted by name or time), *Clear* for the Bluetooth backup, and on Windows `agy models` in a hidden console (issue #6). See `CHANGELOG.md`. |
| `v5.3.0` | `v5.2.1` plus `uninstall.bat` on Windows, Claude Code installed into the user's folder even where another app set HOME elsewhere, the link above Tasks with Tailscale alone, and the tab-switch gesture no longer pasting in a terminal. See `CHANGELOG.md`. |
| `v5.2.1` | `v5.2.0` plus the link above Tasks naming the way the latest message went, Tailscale or Bluetooth. See `CHANGELOG.md`. |
| `v5.2.0` | `v5.1.0` plus the Bluetooth backup set in `⚙` → *Remote Access* (the other computer's address and the channels), apart from the Tailscale part. See `CHANGELOG.md`. |
| `v5.1.0` | `v5.0.0` plus `bt_send.py` over Tailscale first, Bluetooth as the fallback (the other computer's address and token in `⚙` → *Remote Access*), and right button + wheel to switch tabs, as in Vivaldi. See `CHANGELOG.md`. |
| `v5.0.0` | `v4.22.1` plus messages between two computers' AMCs over Bluetooth: `Session HUD/bt_send.py "<tab there>" "<message>"`, the answer coming back the same way, and the link drawn above Tasks. See `CHANGELOG.md`. |
| `v4.22.1` | `v4.22.0` plus, on Windows, no `conhost.exe` left behind by each Antigravity usage read, and each agy call written to `amc-web.log`. See `CHANGELOG.md`. |
| `v4.22.0` | `v4.21.0` plus *Shuffle* for the background slide show: a random order, every picture once a round. See `CHANGELOG.md`. |
| `v4.21.0` | `v4.20.0` plus a slide show of a folder as the background (every 1 to 60 minutes), *Hibernate* in the Session Monitor's right-click menu (several sessions at once; *Terminate* asks first for a busy one), and hibernating tabs hidden. See `CHANGELOG.md`. |
| `v4.20.0` | `v4.19.2` plus a background image of your own: ⚙ → *Theme ▸* → *Background image…*, with its fill, size and opacity. See `CHANGELOG.md`. |
| `v4.19.2` | `v4.19.1` plus Relax mode fixes: a change of weather no longer leaves the map under a green veil on Windows, and a session's person no longer stands on the city wall. See `CHANGELOG.md`. |
| `v4.19.1` | `v4.19.0` plus Relax mode fixes: on Windows the map is drawn again when WebView2 empties it, a lost canvas is remade; the walks are off on every system (WebKitGTK crashed with them), and on Linux it uses much less CPU; zoomed out shows every session; the page reloads after its web process ends. See `CHANGELOG.md`. |
| `v4.19.0` | `v4.18.5` plus your own colours: ⚙ → *Theme ▸* → *Edit colours…* makes a *Custom* theme from any theme, colour by colour. See `CHANGELOG.md`. |
| `v4.18.5` | `v4.18.4` plus a fix for Relax mode's camp drawn without its map on Windows: its off-screen canvases are kept in memory instead of on the graphics card. See `CHANGELOG.md`. |
| `v4.18.4` | `v4.18.3` plus a fix: on a Chinese Windows, developer mode's ⚙ → *Update* no longer stays at *reading GitHub…*. See `CHANGELOG.md`. |
| `v4.18.3` | `v4.18.2` plus: ⚙ → *Send feedback…* lists Relax mode's canvases (size and the colour at their middle), to find why a camp is drawn without its map on Windows. See `CHANGELOG.md`. |
| `v4.18.2` | `v4.18.1` plus: an error Relax mode's drawing (or the first refresh or task read) throws is listed in ⚙ → *Send feedback…* with its file and line. See `CHANGELOG.md`. |
| `v4.18.1` | `v4.18.0` plus fixes: Relax mode draws a village's and a town's camp again, and the page keeps updating (Session Monitor, tasks) when Relax mode's drawing fails. See `CHANGELOG.md`. |
| `v4.18.0` | `v4.17.1` plus, in Relax mode, the idle sessions' people walking the camp's streets, hidden behind what stands in front of them, and a hibernating session shown asleep (lights off, its status in pale purple). See `CHANGELOG.md`. |
| `v4.17.1` | `v4.17.0` plus: the task due-date calendar starts its weeks on Sunday. See `CHANGELOG.md`. |
| `v4.17.0` | `v4.16.1` plus `Session HUD/amc_send.py`: a session can send a message to a hibernating tab, which SendMessage cannot see; AMC wakes it and types the message in. See `CHANGELOG.md`. |
| `v4.16.1` | `v4.16.0` plus: a session with a command still running in the background does not hibernate, and the right-click menu's *Keep awake* keeps a session (one running a `/loop` or a reminder) from hibernating at all. See `CHANGELOG.md`. |
| `v4.16.0` | `v4.15.1` plus hibernating tabs: a session idle for 30 minutes has its process ended to free its memory (about 150 MB) and wakes with a click on its tab, in the same conversation; on Windows, no `conhost.exe` left behind by the Antigravity usage read or a closed tab. See `CHANGELOG.md`. |
| `v4.15.1` | `v4.15.0` plus a Relax-mode wall round only the 5 sessions nearest the plaza, the camp zoomed in to fill the window with little sky, and a bay about 10% larger. See `CHANGELOG.md`. |
| `v4.15.0` | `v4.14.2` plus a bay in Relax mode's bottom-left corner with a wharf that grows with the camp (wooden, then stone with a warehouse, then concrete with an ocean liner and a container ship). See `CHANGELOG.md`. |
| `v4.14.2` | `v4.14.1` plus a lower camera and a stronger perspective in Relax mode, with less sky in view. See `CHANGELOG.md`. |
| `v4.14.1` | `v4.14.0` plus a ✥ *Rearrange* button in Relax mode: buildings move only while it is on, and ↺ *Reset all* puts them all back. See `CHANGELOG.md`. |
| `v4.14.0` | `v4.13.0` plus moving the sessions' buildings in Relax mode by dragging them (right-click → *Reset place* puts one back), a landing with a pier and a moored ship, boats on the river, the city era named Medieval City, and fixes for the wall over the river and a camp at start without its buildings. See `CHANGELOG.md`. |
| `v4.13.0` | `v4.12.0` plus a town's palisade of stakes with gates, and in a metropolis the old city wall's gates kept whole among broken stretches and towers. See `CHANGELOG.md`. |
| `v4.12.0` | `v4.11.3` plus a city in Relax mode with a stone wall, gates and towers winding round its buildings, cobbled streets, the sessions' buildings round the fountain, and medieval street lanterns. See `CHANGELOG.md`. |
| `v4.11.3` | `v4.11.2` plus Relax mode showing its last picture at once when switched to again. See `CHANGELOG.md`. |
| `v4.11.2` | `v4.11.1` plus Relax mode's fireworks no longer going off at every start. See `CHANGELOG.md`. |
| `v4.11.1` | `v4.11.0` plus no usage shown for a limit at 0%, or for a tool whose limits are all at 0%. See `CHANGELOG.md`. |
| `v4.11.0` | `v4.10.1` plus the terminals' font size (⚙ or Ctrl+Shift+= / -) and bars that set the heights of the usage and of the Session Monitor under the tasks. See `CHANGELOG.md`. |
| `v4.10.1` | `v4.10.0` under the MIT license (`LICENSE`). See `CHANGELOG.md`. |
| `v4.10.0` | `v4.9.0` plus *Send feedback…* filling in the GitHub issue: questions to answer, this run's errors, and the version, system and settings, without private data. See `CHANGELOG.md`. |
| `v4.9.0` | `v4.8.0` plus the brief Session Monitor moving under the task list when both ⓘ are on, its bars lined up and a line per session. See `CHANGELOG.md`. |
| `v4.8.0` | `v4.7.1` plus ⓘ buttons that show the usage as short bars only and the session list as name, activity and status only, and a shorter activity line. See `CHANGELOG.md`. |
| `v4.7.1` | `v4.7.0` plus session names using the whole Session column, with the activity line in a thin strip under them. See `CHANGELOG.md`. |
| `v4.7.0` | `v4.6.0` plus a tidier ⚙ menu: *Session Monitor* in a Show group of its own (greyed in Relax), switches marked ☑/☐ and choices ✓. See `CHANGELOG.md`. |
| `v4.6.0` | `v4.5.0` plus Relax mode's names on small wooden signs in the task board's wood. See `CHANGELOG.md`. |
| `v4.5.0` | The same as `v4.4.2`, released as `v4.5.0`: picking several sessions in the session list, the Session Monitor column that can be hidden, developer mode, and no conhost leak on Windows. See `CHANGELOG.md`. |
| `v4.4.2` | `v4.4.1` plus picking several sessions in the session list (Ctrl+click, Shift+click) to copy or terminate them at once. See `CHANGELOG.md`. |
| `v4.4.1` | `v4.4.0` plus ⚙ → *Session Monitor* to hide that column, and on Windows the Antigravity usage read no longer leaving a `conhost.exe` behind every 10 minutes. See `CHANGELOG.md`. |
| `v4.4.0` | `v4.3.0` plus ⚙ → *Developer mode* (after a warning): *Update* to any commit of GitHub's `master`, also ones not released as a version. See `CHANGELOG.md`. |
| `v4.3.0` | `v4.2.1` plus seasons in Relax mode (blossom, autumn colours, snowy trees, by the calendar) and fireworks when the camp reaches a new era. See `CHANGELOG.md`. |
| `v4.2.1` | `v4.2` plus a Relax mode fix: with many sessions no two buildings stand on each other, so each can be double-clicked. See `CHANGELOG.md`. |
| `v4.2` | `v4.1.2` plus weather in Relax mode: clear, cloudy, rain, fog and, in winter, snow lying on the ground, 10 to 20 minutes each with a 3-minute fade between them. See `CHANGELOG.md`. |
| `v4.1.2` | `v4.1.1` plus Relax mode fixes: a city's windows light at night, and a paddock's front fence stands in front of its animals. See `CHANGELOG.md`. |
| `v4.1.1` | `v4.1` plus animals in Relax mode: wild ones in a tribe, cows and horses in fenced paddocks from a village on (a city's outside its wall), dogs in a city and a metropolis; shadows for people and animals. See `CHANGELOG.md`. |
| `v4.1` | `v4.0.2` plus a Relax mode camp seen in perspective: the far side narrower, haze with distance, shadows cast from each picture's outline, and the view framing the buildings; sessions' buildings as trades (smithy, church, tavern…) with a yard of smaller buildings; hills and woods beyond the map's sides. See `CHANGELOG.md`. |
| `v4.0.2` | `v4.0.1` plus a new Relax mode landscape: two continuous mountain ranges with snow on the tops, a sky with clouds, wooded foothills, and ponds, woods and wild flowers on the grass. See `CHANGELOG.md`. |
| `v4.0.1` | `v4.0` plus Relax mode fixes: buildings face the road beside them, street lights only from a city on (lanterns, then modern lamps in a metropolis), and the bar beside the camp resizes it again. See `CHANGELOG.md`. |
| `v4.0` | `v3.5.18` plus a new Relax mode camp: terrain with a river and mountains, a fixed map with wheel zoom, six eras up to a megacity, buildings under construction while a session is busy, and a camp that shows after dark. See `CHANGELOG.md`. |
| `v3.5.18` | `v3.5.17` plus a popup once after *Update*'s restart, listing what the update brought. See `CHANGELOG.md`. |
| `v3.5.17` | `v3.5.16` plus the Relax mode camp growing from a tribe to a city, due dates and history on its board, day and night; Cross-check follow-ups showing what was asked; paths and web links in terminals opening on a click; and *Update* going only to tagged versions. See `CHANGELOG.md`. |
| `v3.5.16` | `v3.5.15` plus getting files back (a full path in a phone *Chat* message or a remote desktop terminal is a download link, and *⬇* on the phone), and *📎* on the remote desktop. See `CHANGELOG.md`. |
| `v3.5.15` | `v3.5.14` plus files dropped on the remote desktop's terminals uploaded to the computer running AMC (with progress), and uploads up to 500 MB (phone and remote desktop). See `CHANGELOG.md`. |
| `v3.5.14` | `v3.5.13` plus the remote desktop's terminals taking the size of the window used last (a click or a key there). See `CHANGELOG.md`. |
| `v3.5.13` | `v3.5.12` plus ⚙ → *Accounts ▸* as a second-layer list. See `CHANGELOG.md`. |
| `v3.5.12` | `v3.5.11` plus *Tasks* and *+* (a new session) on the phone page, and ⚙ → *Restart*. See `CHANGELOG.md`. |
| `v3.5.11` | `v3.5.10` plus *▦ Show as QR code* under each link in ⚙ → *Remote Access AMC ▸*, and ⚙ → *Send feedback…* opening a new GitHub issue instead of an email. See `CHANGELOG.md`. |
| `v3.5.10` | `v3.5.9` plus no Claude section (numbers and pies) in the usage panel or on the phone when Claude Code is not installed. See `CHANGELOG.md`. |
| `v3.5.9` | `v3.5.8` plus a taskbar pin on Windows showing Agent Mission Control's icon and starting it through its launcher (not python). See `CHANGELOG.md`. |
| `v3.5.8` | `v3.5.7` plus the phone's *Chat* button greyed on Antigravity sessions, saying why. See `CHANGELOG.md`. |
| `v3.5.7` | `v3.5.6` plus *New token…* in ⚙ → *Remote Access AMC ▸* (the old links stop working at once) and a warning to keep the links private. See `CHANGELOG.md`. |
| `v3.5.6` | `v3.5.5` plus deleting Cross-check discussions from `+` → *History*. See `CHANGELOG.md`. |
| `v3.5.5` | `v3.5.4` plus replacing a session of the same name (after asking) and deleting closed sessions from `+` → *History*. See `CHANGELOG.md`. |
| `v3.5.4` | `v3.5.3` plus *Update* really restarting Agent Mission Control on Windows. See `CHANGELOG.md`. |
| `v3.5.3` | `v3.5.2` plus *Agy · Switch…* in ⚙ → Accounts, the version at the foot of ⚙, and pasting screenshots on Linux that copy only a file link (or that GTK cannot read). See `CHANGELOG.md`. |
| `v3.5.2` | `v3.5.1` plus ⚙ → *Remote Access AMC ▸* (a guided Tailscale setup, then the phone and remote desktop links), *Theme ▸* and *Default AI ▸* as second-layer lists, and *New Agy session…* in `+`. See `CHANGELOG.md`. |
| `v3.5.1` | `v3.5` plus *Update* (asks, then restarts Agent Mission Control after a new version, also in a folder that is not a git clone), installing a tool from `+` working on Windows, and install and login errors shown. See `CHANGELOG.md`. |
| `v3.5` | `v3.4` plus moving Task Reminder and Session Manager to the new Default AI (after asking), the new tab first reading the last 50 messages, and the phone's chat view reading Codex 0.16x's rollouts. See `CHANGELOG.md`. |
| `v3.4` | `v3.3` plus installing a missing AI tool from `+`: *New … session… (install)* runs Claude Code's, Codex's or Antigravity's own installer in a tab. See `CHANGELOG.md`. |
| `v3.3` | `v3.2` plus ⚙ → *Accounts*: each tool's logged-in account, and *Switch…* to log out and in with another (Claude Code, Codex). See `CHANGELOG.md`. |
| `v3.2` | `v3.1` plus ⚙ → *Default AI* (the tool Task Reminder and Session Manager start with) and *Update from GitHub* installing git when there is none. See `CHANGELOG.md`. |
| `v3.1` | `v3.0` plus forking Codex sessions (`codex fork`), Session Manager and Task Reminder on Codex or Antigravity when Claude Code is not installed, *New Claude session…* in `+`, and ⚙ → *Update from GitHub* and *Send feedback…*. See `CHANGELOG.md`. |
| `v3.0` | `v2.7` plus an installer for a new PC: `install.bat` and `install.sh` offer to install what is missing (Claude Code, Python 3 and its modules, ImportExcel, the font), and Claude Code, Codex and Antigravity are each optional as long as one is there. See `CHANGELOG.md`. |
| `v2.7` | `v2.6.1` plus Relax mode: the Tasks and Sessions columns as a camp, a building per session growing with its messages, people by status, Cross-check campfires, a task board and stamina bars (⚙ → *Layout* → *Relax*). See `CHANGELOG.md`. |
| `v2.6.1` | `v2.6` plus forking a Claude session (right-click → *Fork…*, or `+` → *Fork session…*) and clicking in a Claude or Codex tab focusing it again. See `CHANGELOG.md`. |
| `v2.6` | `v2.5` plus pinned messages (desktop, remote desktop and phone), selecting text by dragging in Claude and Codex tabs, files uploaded from the phone, questions with options in the phone's chat view (the one waiting too, with a hook), and Markdown tables drawn as tables on the phone. See `CHANGELOG.md`. |
| `v2.5` | `v2.4.1` plus the remote desktop (the whole window in another computer's browser over Tailscale) and Cross-check's two word limits (reply 200, conclusion 500). See `CHANGELOG.md`. |
| `v2.4.1` | `v2.4` plus each tool's usage on the phone page, the session menu on a tab's right-click, Codex ticked by default in Cross-check when installed, and no console window flashing for `agy models` on Windows. See `CHANGELOG.md`. |
| `v2.4` | `v2.3` plus the phone page over Tailscale (sessions, chat or terminal view, keys, a message box), images pasted from the clipboard, task results with a history and Discard, sessions reordered by dragging in the session list, and the name Agent Mission Control throughout. See `CHANGELOG.md`. |
| `v2.3` | `v2.2` plus Cross-check: Claude, Codex and Antigravity discuss or review one question in a `⚖` tab, with a summary, follow-ups with a conclusion, the total tokens in the session list, and *Send to…* a session's tab. See `CHANGELOG.md`. |
| `v2.2` | `v2.1` plus themes (`⚙`), Antigravity (`agy`) tabs, the usage panel split per tool (Claude, Codex, Antigravity) with each weekly reset, a pulsing dot on busy tabs, the taskbar icon, and `+` `⇔` `⚙` pinned at the right of the tab bar. See `CHANGELOG.md`. |
| `v2.1` | `v2.0` plus a model per session, Codex tabs, panes as in VS Code (split by dragging a tab onto a pane's edge, tab order by dragging), files dropped on a pane typed in as paths, and Ctrl+Tab between tabs. See `CHANGELOG.md`. |
| `v2.0` | One Agent Mission Control window (`amc_web.py`, pywebview + xterm.js) with the task list, the session monitor and a terminal tab per session; the same code on Windows and Linux. The Agents Launcher only starts this window. |
| `v1.0` | The earlier setup: each session in its own terminal tab (Windows Terminal; on Linux GNOME Terminal with tmux) next to a separate HUD window (`show-session-hud.ps1` / `mission_control.py`). Get it back with `git checkout v1.0`. |

Your own lists and settings - `agents.json`, `Session HUD/hud-config.json`,
`Task Manager/tasks.md` and `Task Manager/TaskDatabase.xlsx` - are not in git
(`.gitignore`). The installer makes each one from its `*.template.*` file the first time
and never overwrites it, so a `git pull` leaves your copies alone.

## Requirements

- Windows 10 or 11
- At least one of these AI tools (the installer offers to install Claude Code):
- Claude Code CLI, with `claude` on PATH (also needed for the scheduled summaries)
- Optional, for Codex tabs: Codex CLI with `codex` on PATH (`npm install -g @openai/codex`,
  which needs Node.js), logged in with `codex login`
- Optional, for Antigravity tabs: the Antigravity CLI with `agy` on PATH, signed in
- Python 3 on PATH, with the modules `pywebview`, `pywinpty` and `openpyxl`:
  `python -m pip install -U pywebview pywinpty openpyxl typing_extensions`
  (Python 3.7 needs the newer `typing_extensions`, or pywebview fails with
  `cannot import name 'Unpack'`)
- PowerShell module ImportExcel, for task status and the Excel sync:
  `Install-Module ImportExcel -Scope CurrentUser`
- Font DejaVu Sans Mono (the HUD's typeface)

## Setup

1. Copy the `Agent-Mission-Control` folder into the folder your Claude sessions should work in.
   That parent folder becomes every tab's working directory.
2. Double-click `install.bat`. It checks what the tools need (Claude Code, Python 3
   and its modules, the ImportExcel module, the DejaVu Sans Mono font) and offers to
   install each missing one just for you, no admin needed (Claude Code with Anthropic's
   installer, Python 3.12 from python.org, the font from DejaVu's GitHub). It makes your
   own `agents.json`, `hud-config.json`, `tasks.md` and `TaskDatabase.xlsx` from their
   templates if they are missing, puts the **Agent Mission Control** shortcut on the desktop,
   and asks which scheduled jobs to register. Nothing is copied elsewhere - the tools run
   from this folder. Run it again after moving the folder.
3. List your tabs in `agents.json` (it starts with one, `Session Manager`; with no Claude
   Code installed it starts empty, so add Codex or Antigravity tabs with `+`): one entry per
   Claude Code session, with a name and a fixed session id (make one with
   `powershell -c "[guid]::NewGuid()"`). Agent Mission Control shows them in this order
   under these names. An optional `"model"` (for example `"sonnet"`) is passed as
   `--model`; the session list's right-click *Model* sets it. A Codex session has
   `"tool": "codex"` and, once Codex has made it, `"thread"` (see *Codex tabs*); `+` →
   *New Codex session…* writes both. An Antigravity session has `"tool": "agy"` and, once
   agy has made it, `"conversation"` (see *Antigravity tabs*). (`"window"` was the Windows
   Terminal window of the old launcher and is no longer used.)
4. Optional: right-click Agent Mission Control's taskbar button → *Pin to taskbar*. The pin
   shows its icon and starts it through the launcher. A pin made before `v3.5.9` shows
   python's icon: unpin it and pin again.

**Uninstall (Windows):** close Agent Mission Control, then double-click `uninstall.bat`. It
lists what it will remove and asks once (type `yes`): the desktop shortcut, the scheduled
jobs `install.bat` registered, its temp files (`%TEMP%\amc-*`), and this folder with your own
files in it (`agents.json`, settings, tasks, pins, reports), which cannot be brought back.
Claude Code, Codex, Antigravity, Python and its modules, ImportExcel, the font and the AI
tools' conversations stay, as other programs may use them.

## Linux

The same tools run on Linux (tested on Linux Mint 22 / Cinnamon, X11) from Python
files next to the Windows ones; `agents.json`, `hud-config.json`, `tasks.md` and the
reports are shared.

| Windows | Linux |
|---|---|
| `install.bat` / `install.ps1` | `./install.sh` (`--check-only` to only check) |
| `uninstall.bat` / `uninstall.ps1` | not yet: delete the folder, the desktop shortcut and the cron jobs by hand |
| `Agents Launcher\Agents Launcher.bat` | `Agents Launcher/launch-agents.py` (desktop shortcut `Agent Mission Control.desktop`) |
| `Session HUD\amc_web.py` | the same file |
| `Task Manager\sync-sheet.ps1`, `show-hud.ps1` | `Task Manager/tasks.py sync`, `tasks.py popup` |
| `Daily Summary\run-*.ps1` + Task Scheduler | `Daily Summary/jobs.py review / daily / weekly` + systemd user timers |

Needs: `sudo apt install python3-webview python3-ptyprocess python3-openpyxl python3-tk fonts-dejavu-core`
and at least one of Claude Code, Codex and Antigravity. `./install.sh` offers to install
what is missing: the packages with one `sudo apt install` (plus `curl` if needed), and
Claude Code with Anthropic's installer.

Differences from Windows:
- Scheduled jobs are systemd user timers (`systemctl --user list-timers 'amc-*'`). A job
  missed while the computer was off runs at the next login.
- The OAuth token for the jobs is read from `Daily Summary/oauth-token.txt` only.

## Settings

- `Session HUD\hud-config.json`:
  - The usage panel's CLAUDE section shows only when Claude Code is installed.
  - The two pies show the account's own 5-hour and weekly usage - the same percentages
    as the Claude app and `/usage`, covering every machine on the login - read once a
    minute from Anthropic's usage endpoint with the token Claude Code keeps in
    `%USERPROFILE%\.claude\.credentials.json` (sent nowhere else, never displayed).
  - `costCap5h`: fallback when that cannot be fetched - budget for one 5-hour block, in US
    dollars at API list price, measured from this machine's transcripts (left pie).
  - `costCapWeek`: fallback budget for one week, same unit (right pie).
  - `weekResetWeekday` / `weekResetHour`: when the weekly budget resets
    (weekday 0 = Monday ... 4 = Friday; hour 0-23).
  - `modelPrices` (optional): override or add list prices, USD per million tokens as
    `[input, output, cache write, cache read]`, e.g. `"opus-5-5": [4, 20, 5, 0.2]`.
    Built-in prices cover Opus 5.5 / 5, Sonnet 5.5 / 5 and Haiku 5.5; other models
    are charged like Sonnet.

## Phone

Off until you turn it on. Agent Mission Control can serve a page for your phone: the
running sessions, each one's conversation or terminal, and a box to type into it.

- **Guided:** `⚙` → *Remote Access AMC ▸* walks through it: *Install Tailscale* (its own
  installer in a tab), *Log in to Tailscale* (`tailscale up`), *Turn on remote access* (a
  new token and the remote desktop on 8771 in `hud-config.json`, served at once), then shows
  both links, `http://<Tailscale address>:8770/#t=<token>` (phone) and `…:8771/#t=<token>`
  (remote desktop); click one to copy it, or *▦ Show as QR code* under it to scan it with the
  phone's camera (the same row again hides it). On the other device, install Tailscale and log in
  with the same account, then paste the link. Keep the links to yourself: anyone with one
  who can reach your Tailscale network can control this computer through its AI sessions.
  *New token…* (after asking) makes a new one; the old links stop working at once.
- **Turn it on by hand:** add `"remote": {"token": "<a long random string>"}` to
  `Session HUD/hud-config.json` and restart Agent Mission Control. Remove the block to turn
  it off.
- **Network:** it listens only on this computer's [Tailscale](https://tailscale.com)
  address (`tailscale ip -4`), port 8770, so only devices on your Tailscale account reach
  it, encrypted. Install Tailscale on the computer and the phone with the same login. It
  starts within 30 seconds of Tailscale coming up. `"host"` and `"port"` in the block
  override the address and port.
- **Open it:** `http://<Tailscale address>:8770/#t=<token>` once; the phone keeps the
  token and drops it from the address, so later just `http://<Tailscale address>:8770/`
  (it can be added to the home screen). Every request without the token gets 403.
- **Usage:** a line per tool with its limits in percent used, the same numbers as the
  usage panel: Claude `5H` and `WEEK`, Codex's windows, Antigravity's model groups. A
  tool shows once it has numbers (Antigravity only when `agents.json` has an agy session).
- **Top:** a list of the running sessions with their status; the closed ones are under
  *History*, and picking one opens it, as the desktop's `+` → *History* does.
- **Chat / Term:** *Chat* (the default) shows only the messages typed and the replies,
  without tool calls or thinking (Claude and Codex), and a pulsing *thinking…* line at
  the bottom while the session is busy. Markdown tables show as tables, each one
  scrolling sideways on its own when wider than the screen. *Term* shows the tab's terminal at
  the desktop's size; switch to it to see a permission prompt. Antigravity sessions show
  *Term* only (their conversations are stored in a binary format). A− / A+ change the
  text size.
- **Questions with options** (Claude's AskUserQuestion) show in *Chat* with numbered
  options (`❓`), and the answer as `✅ …`. While one waits for an answer, Claude Code has
  not written it to the transcript yet; to see it in *Chat* then (in a framed box at the
  bottom, answered with the number keys), add these hooks to `~/.claude/settings.json`
  (each computer has its own; on Windows use `python`). Without them, answer in *Term*.
  ```json
  "hooks": {
    "PreToolUse":  [{"matcher": "AskUserQuestion", "hooks": [{"type": "command", "command": "python3 \"<repo>/Session HUD/ask_hook.py\""}]}],
    "PostToolUse": [{"matcher": "AskUserQuestion", "hooks": [{"type": "command", "command": "python3 \"<repo>/Session HUD/ask_hook.py\""}]}]
  }
  ```
  The hook keeps the waiting question in `<temp>/amc-ask/<session id>.json` and removes it
  once answered; it always exits 0, so it never stops a question.
- **Keys:** `1 2 3 ↑ ↓ ⌫ Enter Esc ⇧Tab` are typed straight into the session, enough to
  answer a permission prompt. Permission prompts still show in the desktop tab too.
- **Message box:** *Send* types the text into the session and submits it, as if typed
  at the desktop.
- **📎 Files:** pick photos or files (up to 500 MB each); each one is saved on this
  computer as `<temp>/amc-paste/phone-<time>-<name>` and its path added to the message
  box, so Claude or Codex can read it.
- **⬇ Getting files back:** a full path of this computer in a *Chat* message (`C:\...`,
  `/a/b/...`, `~/...`, or one in backticks with spaces) is a link: tap it and the file comes
  to the phone (up to 500 MB, its progress under the screen). *⬇* next to 📎 takes a path
  typed in, for one the *Term* view shows. Any file Agent Mission Control can read here can
  be fetched this way, so keep the link and token to yourself.
- **Web links:** an `http://` or `https://` address in a *Chat* message is a link that opens
  in the phone's browser. In the *Term* view it is not a link.
- **📌 Pins:** tap a message in *Chat*, then *📌 Pin*. The session's pins show in a line
  above the chat (`📌 2 · <the latest>`); tap it for the list, `×` unpins. They are the
  same pins as the desktop's.
- **+ New session:** pick one of the AI tools installed on the computer (the Default AI
  first), type a name, *Create*; the page moves to it. A name already there asks before
  replacing. A missing tool is installed from the desktop's `+`.
- **Tasks:** the desktop's task list in place of the session. Change a task's date and
  status where they show (*Finished* and *Discard* ask for the result or reason), *History*
  has the finished and discarded ones with *Restore*, and the box at the bottom writes to
  Task Reminder (its reply is in its session). The desktop's list follows at once.

## Remote desktop

The whole Agent Mission Control window in another computer's browser, over the same
Tailscale network and token as the phone page.

- **Turn it on:** add `"desktopPort": 8771` to the `"remote"` block of
  `Session HUD/hud-config.json` and restart Agent Mission Control.
- **Open it:** `http://<Tailscale address>:8771/#t=<token>` once, then
  `http://<Tailscale address>:8771/`. The other computer needs Tailscale on the same login.
  A browser that keeps nothing (private mode) asks for the token again on reload.
- **What works:** everything the window here does: the tasks, the session list, usage,
  the tabs and typing into them, the menus. Both pages work on the same sessions at once.
- **Terminal size:** both windows type into the same terminals, which have one size: the
  window used last sets it. A click or a key in the browser gives the shown terminals the
  browser's pane size (and resizing the browser follows while it is the one in use); a
  click or a key in the window on this computer takes them back. Meanwhile the other
  window's copy is drawn at a size that is not its own until it is clicked.
- **Files:** drop files from that computer on the page, or pick them with the upload button
  (an arrow up) left of `+` (for an app window that does not take drops): each one is
  uploaded here (up to 500 MB, its progress at the bottom right) as
  `<temp>/amc-paste/phone-<time>-<name>`, and its path here is typed into the pane it was
  dropped on, otherwise the active tab.
- **Download:** the download button (an arrow down) left of the upload one opens this
  computer's folders (from its home; on Windows a drive list too; where it was last after
  that), sorted by name or by the time last changed, newest first (the choice kept; folders
  first either way). Click a file or a folder and *Download*, or double-click a file: it comes to that
  computer's downloads, a folder as `<name>.zip` (its files together up to 500 MB). Anyone
  with the link can so see and take any file this Windows or Linux user can read.
- **Paths in terminals:** a full path in a terminal of the window on this computer is a link
  too: click it and the file opens with its default app (a program or a script: its folder,
  so a click starts nothing). A path with spaces works without backticks too: the words
  after it are tried, longest first, until a file is there.
- **Web links in terminals:** an `http://` or `https://` address in a terminal is a link
  (also when it goes on in the next row). Click it and it opens in the default browser of
  the computer you are at: this one in the AMC window, the other one on the remote desktop.
- **Getting files back:** a full path of this computer in a terminal is a link (underlined
  under the mouse, also when it goes on in the next row, wrapped by the terminal or broken
  by the AI): click it and the file downloads
  to that computer (up to 500 MB, its progress at the bottom right).
- **Not available there:** pasting an image from this computer's clipboard (the button
  path; Ctrl+V of an image in that browser saves it here).

## Relax mode

The Tasks and Sessions columns can be a camp seen from a tilted camera instead: ⚙ → *Layout* →
*Relax* (*Office* goes back). The choice is kept per computer; the terminals stay as they are.

- **A building per session**, scattered about the camp, its name on a small wooden sign
  under it, in the task board's wood. It grows with
  the messages typed into the session: a campfire at 0, a tent from 1, a cabin from 10, a
  house from 50, a tower from 200 (Antigravity, whose conversations cannot be read: 6 per
  hour open). An ended session is a wreck with its name on a weathered grey sign.
- **The whole camp grows too**, with the messages of all the sessions in `agents.json`,
  ended ones included: a tribe from 0, a village from 100, a town from 500, a medieval city from 1000,
  a metropolis from 5000 and a megacity from 10000. Roads go from dirt paths to stone to a
  city's cobbled streets round a paved square, the sessions' buildings round its fountain,
  with a stone wall, gates and towers winding round the heart of the town (the 5 sessions'
  buildings nearest the plaza; the rest stand outside it) between its buildings (a town
  has a palisade of stakes), then asphalt, with only the old wall's gates and some broken
  stretches and towers left; at night a city's and a metropolis's windows light up, and a
  city's street lanterns cast pools of light. The top left of the camp shows what it is now and when the
  next one comes. Deleting a session from `agents.json` takes its messages off the count,
  so the camp can shrink back.
- **Buildings that are nobody's** appear as it grows, one for each 100 messages up to 1000,
  then one for each 500: houses, shops, farms, mills, a church, a town hall, later towers and
  parks. At each new era a random half of those standing go up one style, so old and new
  stand together. Everyone keeps their place from one era to the next.
- **The sessions' buildings** always take on the new era's style, and are drawn bigger than
  the rest: in a metropolis a stall, a shop, flats, an office and a skyscraper, with teal or
  red roofs so that they stand out. From a village on, a session's house or tower may be a
  trade instead, fixed per session: a shop, smithy, tavern, sawmill or warehouse for a house,
  a church, town hall or windmill for a tower (in a metropolis a café, a mall or other
  towers). Each also has a yard of one or two smaller buildings behind it, such as a farm, a
  stall or a shed.
- **The map** is the same size in every window, seen in perspective: its far side (the top)
  is drawn at about a third of the width of the near side, seen from low down (about 26
  degrees over the ground), the ground hazier with distance, and
  every building and tree casts the shadow of its own outline. Zoomed all the way out the
  camp fills the window's height, from its highest roof down, with only a strip of sky
  (up to a quarter of its width, at the sides, may be out of view); the wheel zooms around the pointer and
  dragging moves the map; names stay one size, and those that would overlap wait for you
  to zoom in. Hills and woods lie beyond its sides.
- **Its person**, near it: working while the session is busy, waving while it waits for
  you, sitting by its door while idle or hibernating, and now and then strolling about in
  front of it. (The walks along the streets of v4.18.0 are switched off for now: WebKitGTK's
  web process crashed and used much more CPU with them.)
- **A hibernating session** keeps its building, its lights off at night (a city's windows
  dark), and *hibernating* in pale purple on its sign.
- **Animals:** deer, stags, foxes and wolves in a tribe; from a village on, cows and horses
  (with a donkey and an alpaca) in fenced paddocks, and some wild ones about; in a city its
  horses' paddock lies outside the wall, with dogs in the streets; in a metropolis dogs, a
  deer and a fox. They graze, wander and stand, and keep still at night (20:00 to 5:30).
  People and animals cast shadows too.
- **The river:** from a village on a wooden landing on the bank nearest the plaza with a
  rowboat tied to it, and from a town a moored sailing ship; rowboats go slowly up and down
  the river (fishing and small sailing boats in a metropolis; at its landing a speedboat and
  a tug).
- **The bay:** the bottom-left corner is a bay of the sea, with a beach. From a village a
  wharf runs along it, standing above the water: wooden on posts with 2 piers, fishing boats
  and goods; from a town a stone quay with 3 piers, a moored ship and a warehouse on a
  platform over the water (a Medieval City: 4 piers, two ships); a metropolis's is concrete,
  with an ocean liner, a container ship, tugs, speedboats and shipping containers.
- **A Cross-check discussion** is a campfire with its models on the logs around it; the one
  answering stands, and the fire burns while a step runs.
- **Mouse:** hovering shows the name, status and messages; double-click shows the tab
  (an ended one starts again, a discussion opens); right-click is the session list's menu.
  ✥ *Rearrange* (top right) lets you move the sessions' buildings: drag one, a green ring
  shows where it can go, red where not (the water, off the map, another session's building);
  the others stay where they are, and the place is kept on this computer. ✓ *Done* ends it;
  ↺ *Reset all* puts them all back, right-click on one → *Reset place* only that one.
- **Top:** the open tasks on a board (click a date or a status to change it, as in the
  Tasks column; *History* shows the finished and discarded ones, and a click on a status
  there restores it), *⚡ Stamina*, each tool's limits left, and the box to Task Reminder.
- **Day and night**, by this computer's clock: daylight from 8:00 to 16:30, then dusk, night
  from 19:30 to 5:00 with the sessions' buildings and, from a city on, the street lights lit, then dawn. Names
  and status badges stay as bright as by day.
- **Weather**, from the clock, the same in every window: clear, cloudy (a sky full of
  cloud), rain, fog, and from November to February snow (lying white on the ground). Each
  lasts 10 to 20 minutes, and the next is always different; a change fades in over 3
  minutes. Rain and snow fall in the world, far drops smaller; animals stand still in rain.
  The top left shows the weather now.
- **Seasons**, by this computer's calendar: in spring some trees blossom and there are more
  wild flowers; in autumn most trees turn orange, red or yellow and the grass is golden; in
  winter the trees carry snow and the round ones are bare. The top left shows the season.
- **Fireworks** when the camp reaches a new era, for about 10 seconds, with the news at the
  top ("Town → City"). Once for each era on each computer; not the first time Relax mode
  is shown.
- It draws only what changes, and nothing while the window is hidden or in Office mode. In
  the full window at a town (measured at `v4.0.1`) it took about 9% of one CPU core, as much as Office mode did then;
  at the biggest era, measured only on a test page without terminals, about 5%.
- On Windows, if WebView2 empties the window's picture of the map (seen after another
  window had covered it: plain green with only squares of map around the people), it is
  drawn again within 2 seconds.
- The pictures come from Kenney's *Survival Kit*, *Fantasy Town Kit*, *City Kit (Commercial)*,
  *Car Kit* and *Watercraft Kit* (CC0, [kenney.nl](https://www.kenney.nl)) and Quaternius' *Medieval Village
  MegaKit* and *Ultimate Animated Animal Pack* (CC0, [quaternius.com](https://quaternius.com)), some of them recoloured or stretched; `Session HUD/tools/relax_art.py` makes them, once
  (`relax_lit.py` then makes the city's lit windows from them).

## Task list

`Task Manager\CLAUDE.md` tells a Claude session how to keep the task list:
the `tasks.md` format, how tasks are ranked, and when to sync the Excel file.
Talk to any session started in the working folder ("add a task: …", "… is done")
and it edits `tasks.md`; the Agent Mission Control picks the change up within 30 seconds.

## Working in the window

- **Tabs:** the right column has a tab per running `agents.json` session. The ones ticked
  *Open on start* (the session list's right-click menu) start with the window; `+` →
  *History* starts any other listed one (its `✕` deletes a closed one from `agents.json`, after
  asking; the conversation stays in its tool's history), `×` ends one. A new session or fork
  with a name already there asks first, then replaces that one in its place. Type into a tab as into any terminal. Closing the
  window ends every tab; the conversations are kept and resume next time. A session
  already running in another terminal is left there and gets no tab.
- **Hibernating:** a tab's session idle for 30 minutes (no turn running, not waiting on a
  question, nothing typed) has its process ended to free its memory, about 150 MB each. Its
  tab and its pane are hidden, and the Session Monitor shows it as *hibernating*. A
  double-click on its row in the Session Monitor (on the phone page, the session under
  *Hibernating*) starts it again in the same conversation, in the focused pane; text
  sent to it from a chat box wakes it first. While hibernating, SendMessage from other sessions
  cannot reach it (its process is gone, so it is not listed); a session can still send it a
  message through AMC, which wakes it and types the message in, headed
  `[message from <sender tab> via amc_send]`:
  `python3 "Session HUD/amc_send.py" "<tab name>" "<message>"` (prints `sent` or what went
  wrong). For Claude sessions to use it on their own, add a rule to `~/.claude/rules/` such as
  "when ListAgents does not list the session, send it with amc_send.py" with the full path.
  A question it was waiting on or a `/loop` it ran is gone. Not hibernated:
  - a session with a command still running in the background (a process under it that started
    a minute or more after its tab), such as a long build Claude left running;
  - a session ticked *Keep awake* in the right-click menu (saved as `"keepAwake"` in
    `agents.json`): tick it for one running a `/loop` or a reminder;
  - a new Codex or Antigravity tab whose conversation is not found yet.
  Scheduled jobs outside the window (Daily Summary's Task Scheduler jobs, `/schedule` in the
  cloud) are not affected. To put an idle session to sleep at once, right-click its row in the
  Session Monitor → *Hibernate*; with several rows picked, all those that can sleep. It skips,
  with the reason under the Session Monitor, a session that is busy or waiting, ticked *Keep
  awake*, or running a command it started. *Terminate* on a session that is busy or waiting
  asks first in the menu: click it again to end it.
- **Messages to the other computer's AMC, over Bluetooth:** with an AMC on each of two
  computers, a session on one can message a tab on the other:
  `python3 "Session HUD/peer_send.py" "<tab name there>" "<message>"` (prints `sent` or what went
  wrong; `bt_send.py`, its old name, still works). It goes through this AMC, Bluetooth RFCOMM channel 7, and the other AMC, which types
  it into that tab (waking it first), headed with the sending tab, its computer and the full
  command to answer with. Setup: pair the two computers in the system, then on each, in `⚙` →
  *Remote Access* → *Bluetooth backup*, the other one's Bluetooth address and the two channels,
  *Save*, and restart AMC (kept in `Session HUD/hud-config.json` as
  `"bluetooth": {"peer": "AA:BB:CC:DD:EE:FF", "channel": 11, "peerChannel": 8}`). Each computer
  linked is kept in a list there (`"btPeers"`), named as paired: *Use* on one makes it the one in
  use (restart AMC to listen for it), *Forget* removes it, and forgetting the one in use turns
  the backup off (messages then go over Tailscale only; restart AMC to stop listening).
  `"channel"` is where this computer listens and `"peerChannel"` where the other does, so they
  are set crosswise: 11 and 8 on one, 8 and 11 on the other (the pair that works between Linux
  and Windows). Avoid channel 7: Windows connecting to it on Linux failed (WinError 10048) for a
  reason not yet known. Above Tasks, two computers (this one on the left) and, after the other's
  name, an icon for the way the latest message went (a grid of dots for Tailscale, the Bluetooth
  rune for Bluetooth; before any, the way tried first) show
  the link: the line between them green when the latest message went through, red when it
  failed, yellow before any, grey and dotted when this AMC is not listening; a breathing dashed
  arrow runs right while this computer sends and left while it receives. With groups, each
  other computer has a row of its own, its group's name after its name; the icon for the way
  comes before the name. Hover a row for its channels and its latest messages. The rows are folded into
  one line by default (`▸ ⇄ 4 computers: 2 ok, 1 failed, 1 new`, the ⇄ coloured by the worst):
  click it to show or hide them. Double-click a row for that computer's remote desktop page
  (port 8771) in the browser, with its token when *Direct link* keeps one; else the page asks.
  Only that address may connect; what it sends is typed into a session, so keep it off
  with strangers near.
- **Messages to the other computer's AMC, over Tailscale:** the same `peer_send.py` goes over
  Tailscale first when its part of `⚙` → *Remote Access* is set, and over Bluetooth (the
  *Bluetooth backup* part below it) only when the other AMC cannot be reached that way. Setup,
  on each computer: turn remote access on, click *Copy this computer's token*, and on the other
  one paste it under *Its token* with this computer's Tailscale address, then *Save*. Each computer
  linked once is kept, named by its Tailscale device name, so going back to it needs no address
  or token again: *Use* makes it the one messages go to, *Forget* removes its token from here.
  They are kept in `hud-config.json` as `"peers"`, the one in use as `"peer"` (never committed). The token gives full control of the AMC it
  belongs to: after *New token* on one computer, paste the new one on the other. The message is
  headed `via peer_send (Tailscale)` or `(Bluetooth)`, and the link above Tasks shows both. It shows with
  Tailscale alone too, grey while this computer's remote access is off (no messages can come in).
- **⚙ → Remote Access** opens on an overview: Tailscale's steps, then one row for each part with
  what it holds now (*Phone and remote desktop links*, *Groups*, *Direct link*, *Bluetooth
  backup*); each part is a page of its own, with *◂ Remote Access* back. A menu taller than the
  window scrolls inside it.
- **Groups of computers:** in `⚙` → *Remote Access* → *Groups*, *Create group* (this computer is
  its first member), then *Add computer* lists the AMCs on the Tailscale network not in it yet;
  *Invite* one, and its AMC asks at the top of its window whether to *Allow* or *Deny*. Once it
  allows, every member has it, with no token copied. Then a session on any member can message a
  tab on another: `python3 "Session HUD/peer_send.py" "<computer>/<tab name>" "<message>"`, and
  the message tells how to answer the same way. Only members can: a message must carry the
  group's key and come from a member's Tailscale address. *Remove* takes a member out (its
  messages are refused from then on), *Leave* takes this computer out. Every change goes to all
  members, and each AMC asks the others for the group at start and every 10 minutes, so one that
  was off catches up. Kept as `"groups"` in `hud-config.json` (never committed). Tailscale only;
  each computer needs this version of AMC.
- **Session list:** double-click a session to show its tab (a session with no terminal,
  such as a scheduled `claude -p` job, says it is a background job). Right-click for Copy,
  Copy all rows, Open on start, Terminate, Fork and Model; right-clicking a tab in the tab bar
  opens the same menu for its session. Drag a session up or down to reorder
  it; the order is saved in `agents.json`, so the tab bar follows. Ctrl+click adds or
  removes a session, Shift+click picks a range; right-click on one of them to *Copy* or
  *Terminate* them all at once (the other items are for one session only).
- **Selecting and pinning text:** drag in a tab to select (double-click: a word), also in
  Claude and Codex, which take the mouse: there the left button selects instead of
  reaching them; the wheel still scrolls them. Right-click the selection for *📌 Pin* or
  *Copy*. A pane with pins has a line on top (`📌 2 · <the latest>`); click it for the
  list, `×` unpins. Each session has its own; they are kept in `pins.json` next to
  `agents.json` and shared with the remote desktop and the phone page.
- **Model:** the right-click menu's *Model* picks what the session runs on: *Claude
  default* (no `--model`, so Claude Code picks by plan and version), `fable`, `opus`,
  `sonnet` or `haiku`. The choice is saved as `"model"` in `agents.json` and passed as
  `--model`. An idle tab restarts on it at once and resumes the same conversation; a busy
  or waiting one is not interrupted and takes it at its next start. Sessions not in
  `agents.json` have no Model choice. A Codex session lists *Codex default* and the
  models Codex's own picker shows (from `~/.codex/models_cache.json`), passed as `-m`.
  An Antigravity session lists *Antigravity default* and what `agy models` lists, passed
  as `--model`.
- **Fork:** right-click a Claude session → *Fork…*, or `+` → *Fork session…* and paste
  any Claude session id (one not in `agents.json` or from another folder too), then type
  a name. It adds a session with that name, a new id, the source's model and
  `"fork_of": "<source id>"` to `agents.json` and starts its tab with
  `claude --resume <source id> --fork-session --session-id <new id>`: the conversation so
  far, going on under its own id, while the source stays as it was. Later starts resume
  the fork as any other session. A Codex session forks the same way with
  `codex fork <its thread>` (`"tool": "codex"`, `"fork_of": "<thread>"`); its new thread is
  found as a new Codex tab's is. Antigravity sessions cannot be forked.
- **Installing a tool:** in `+`, a tool that is not installed shows as *New … session…
  (install)*. Clicking it offers *Download and install it*, which opens an `Install …` tab
  running the maker's own installer into your user folder, no admin (Linux:
  `curl -fsSL https://claude.ai/install.sh | bash`, `https://chatgpt.com/codex/install.sh | sh`,
  `https://antigravity.google/cli/install.sh | bash`; Windows: the same with `install.ps1`
  through `irm … | iex`). Answer its questions there; Enter closes it. PATH is read again
  after it, so `+` → *New … session…* works without restarting. Log in at its first start.
  When it cannot start, the menu says why; the tab's output also goes to
  `Session HUD/amc-web.log` (Windows).
- **Codex tabs:** `+` → *New Codex session…* adds a session with `"tool": "codex"` and
  starts `codex` in its tab (with `prompts/<name>.md` as its first message when that file
  exists). Codex chooses the session id itself and writes its transcript
  (`~/.codex/sessions/<year>/<month>/<day>/rollout-…-<id>.jsonl`) only at the first
  message, so the id is saved as `"thread"` in `agents.json` once you have sent one; from
  then on the tab runs `codex resume <thread>`. Until then the session list shows `new`
  in place of the id, and a tab closed before its first message starts a new conversation
  next time. The list shows only the Codex tabs of this window (Codex has no registry of
  running sessions) and only busy or idle: a Codex session waiting for an approval shows
  busy. The usage panel's CODEX line and pie are the account limits Codex wrote after its
  latest turn on this computer, one pie per limit window the plan has (the free plan has
  one, 30 days), so use elsewhere shows after the next turn here.
- **Antigravity tabs:** `+` → *New Agy session…* adds a session with
  `"tool": "agy"` and starts `agy` in its tab (with `prompts/<name>.md` through `-i` when
  that file exists). Like Codex, agy makes the conversation at the first message
  (`~/.gemini/antigravity-cli/conversations/<id>.db`); its id is then saved as
  `"conversation"` and the tab runs `agy --conversation <id>` from then on. The first
  start in the working folder asks whether to trust it; answer it in the tab. Busy or
  idle comes from the conversation's last step; a turn stopped with Esc shows idle about a
  minute later.
- **Cross-check:** `+` → *Cross-check…* asks Claude, Codex and Antigravity (each with
  its model; every installed tool is ticked by default, on Sonnet, Codex's own default
  and agy's medium Flash) one question. *discuss*: all answer,
  then each round sees the others' answers and revises; the lead sums up. *review*: the
  lead answers, the others review, the lead replies; the first reviewer sums up. Rounds 1–3
  (default 2) and two word limits: each reply (default 200) and the summary and each
  conclusion (default 500); 0 = none. It opens as a `⚖` tab:
  the rounds side by side, a follow-up box at the bottom (what you asked shows above the answers; every participant answers, then
  one writes the conclusion). Each participant runs in print mode (`claude -p`, `codex
  exec`, `agy -p`) on a conversation of its own, resumed every turn; it can read the
  working folder but changes nothing, and every turn uses that tool's quota. *Send to…* on
  a summary or conclusion types it into a session's tab, to be acted on there. In the
  session list a discussion shows with `⚖` and the tokens of all its models; right-click:
  Open on start, Terminate (ends the step under way and closes the tab), Settings… (name,
  models, lead, word limit). Saved in `Session HUD/discussions/` (not in git); the latest
  ones reopen from `+` → *History*, where `✕` deletes one for good (after asking; not while
  it runs). Codex in a discussion is not tried yet.
- **Usage:** one section per tool. CLAUDE: the 5-hour block, today and this week, when
  the week resets (the account's time, otherwise `weekResetWeekday` / `weekResetHour`),
  and the models used. CODEX: each limit window with its reset. ANTIGRAVITY (when
  `agents.json` has an agy session): the weekly limit of each model group, read from a
  hidden `agy` → `/usage` every 10 minutes (about 5 seconds; no model quota is used and
  no conversation is made). A limit at 0% is not shown, nor a tool whose limits are all at 0%.
- **Fewer details:** ⓘ at the right of *Session Monitor* shows the usage as one line per tool,
  each limit a short bar with its percent; ⓘ beside *Session* shows the session list as the
  name, its activity line and the status only, one line each. Each lights up while on, as
  Tasks' clock does, and is kept for next time. With both on, the Session Monitor moves under
  the task list and its column goes, so the panes get that room; the Tasks column is widened
  to at least 300 px meanwhile.
- **Columns:** drag the bars between the three columns to resize them; the widths are kept.
  `⚙` → *Show* (Office only) hides or shows each part: *Tasks*, *Connection* (the link above
  Tasks), *Session Monitor* and *Sessions* (the panes); the menu stays open while you switch them.
  The columns left take the room (the Tasks column goes when both Tasks and Connection are off;
  with Sessions off a narrow strip keeps `⚙`), at least one column stays, and the choice is kept.
- **Keys:** Ctrl+Tab / Ctrl+Shift+Tab switch to the next / previous tab; the mouse
  wheel over the tab bar scrolls it. **Mouse gesture** (as in Vivaldi): hold the right button
  and turn the wheel, down for the next tab, up for the previous, anywhere in the window. The
  right-click menu then shows when the button comes up, and not at all when the wheel turned.
- **Font size:** `⚙` → *Font size* − / + (9 to 24), or Ctrl+Shift+= / Ctrl+Shift+- and
  Ctrl+Shift+0 for 14, sets the terminals' text size; it is kept for next time.
- **Heights:** drag the bar under the usage to give it more or less room than the session
  list; with the Session Monitor under the tasks, the bar above it sets its height. A
  double-click on a bar gives back the height it had; the heights are kept.
- **Files:** drag files from the file manager onto a pane to type their full paths
  into that tab.
- **Images:** Ctrl+V (or Ctrl+Shift+V) with an image on the clipboard saves it as
  `amc-paste/paste-<time>.png` in the temp folder (`/tmp` on Linux) and types its path
  into the tab; Claude reads the image when the message is sent. Text pastes as before.
  A screenshot tool that copies only a file link pastes that file's path. On Linux, when
  GTK finds no image, `wl-paste` or `xclip` are asked, and a paste that finds none writes
  what the clipboard offered to `Session HUD/amc-web.log`.
  Ctrl+V is a paste now, no longer passed to the program.
- **Tab status:** the dot in each tab is its session's status colour (busy cyan, idle
  green), and pulses while the session is busy. A tab not on screen blinks when its session finishes or waits for you.
- **Panes (as in VS Code):** drag a tab from the tab bar onto the terminal area. Dropped
  on a pane's left, right, top or bottom edge it gets a new pane there; dropped on a
  pane's middle it replaces that pane's tab. Panes nest freely (side by side, one above
  the other, or both), and the bars between them drag to resize. A tab you click goes
  into the focused pane, or focuses the pane already showing it; click a pane to focus
  it. `⊟` at a pane's top right closes the pane (its session keeps running and its tab
  stays in the bar); a pane whose session ends closes by itself. The layout is kept for
  the next start, minus the sessions not running then.
- **Tab order:** drag a tab along the tab bar; a bar shows where it will go. The order is
  saved in `agents.json`, so it stays next time and the session list follows it.
- **Full width:** `⇔` at the right of the tab bar hides the task and session columns so
  the panes get the whole window; `⇔` again brings them back.
- **Theme:** `⚙` at the right of the tab bar → *Theme ▸* lists the themes: Classic (the original
  green on black, the default), Dark, Light, Monokai, Solarized Dark, Solarized Light,
  Dracula, Nord, Gruvbox Dark and One Dark. The theme colours the whole window and the
  terminals, and is kept for the next start. *Theme ▸* → *Edit colours…* opens a palette
  for your own theme, *Custom*: pick a theme to start from, then click any of its 19 colours
  (15 for the window, such as Background, Accent, Busy and Waiting, and 4 for the terminals:
  background, text, cursor, selection) to change it in the system's colour picker. The window
  follows as you pick. Custom is then in the list with the others, kept on this computer.
  *Theme ▸* → *Background image…* puts a picture of yours over the window, see-through: choose
  it, how it fills the window (Fill, Fit, Stretch, Centre, Tile), its size (Centre and Tile)
  and its opacity. Clicks go through it. It is saved as `Session HUD/web/user-background.<ext>`,
  so the remote desktop page shows it too, and is not shown in Relax mode. *Source* → *Slide
  show of a folder* shows a folder's pictures in turn, in name order: type its path (Enter) or
  *Browse…*, set *Every* 1 to 60 minutes (5 at first), and *Next ▶* changes it at once. *Shuffle*
  plays them in a random order, each once a round, with a new order every round (three pictures
  or more). The picture shown is copied to `Session HUD/web/user-background-slides/`; it waits
  in Relax mode and while the browser engine reports the page hidden.
- **Default AI:** `⚙` → *Default AI ▸* picks Claude, Codex or Antigravity (only the installed
  ones) for `Task Reminder` and `Session Manager`, made on their first send. Kept as
  `"defaultTool"` in `Session HUD/hud-config.json`. When those two are already on another
  tool, it asks: *Move them to …* gives each a new entry in its place (new id, the new
  tool, no model) and restarts it if it was open; its last 50 messages go to
  `Agents Launcher/handoff/<name>.md` (not in git), which the new tab reads first. The old
  conversation stays in the old tool; Antigravity's cannot be read, so it starts fresh.
  *Only for new ones* leaves them as they are. With none picked: Claude Code, otherwise
  Codex, otherwise Antigravity.
- **Accounts:** `⚙` → *Accounts ▸* shows the account each installed tool is logged in with
  (`claude auth status`, `codex login status`). *Switch…* opens a `Claude login` / `Codex
  login` tab that runs the tool's own logout and login (the browser opens for the new
  account), then closes on Enter. Every tab of that tool uses the new account from then on.
  *Agy · Switch…* opens an `Agy login` tab running `agy` with `/logout` typed in; type
  `/login` there, then quit agy (Ctrl+C) to close it (agy cannot say which account it uses).
- **Update:** `⚙` → *Update* asks first, then moves this folder forward to the newest version
  tag on GitHub's `master` and shows how it went. Commits after that tag are not taken, as
  they may still have bugs, and a copy already past it stays where it is. With a new version, Agent Mission Control restarts itself through its
  launcher (every tab restarts, conversations go on) and shows once what the update brought
  (the titles from `CHANGELOG.md`); already up to date or an error, it does not.
  A folder that is not a git clone (a downloaded zip, a copy) is made one at that tag: your own
  files (`agents.json`, `hud-config.json`, `tasks.md` ...) stay as they are, and a file of
  the tools that differs from GitHub's is copied to `.update-backup/<time>/` before it is
  replaced. In a clone, a file changed here (or one not tracked) that the new version would
  overwrite is moved there the same way, and the message names it. With no git, it installs it
  first: on Windows the latest MinGit (Git for Windows' zip, no admin) into
  `%LOCALAPPDATA%\Programs\MinGit`, used by Agent Mission Control only; on Linux
  `apt-get install git` behind the system's password box.
- **Developer mode:** `⚙` → *Developer mode* turns on only after you agree to a warning,
  on this computer only (`hud-config.json`). *Update* then lists the last 30 commits of
  GitHub's `master` (tags marked, the current one with `●`) and moves to the one you pick,
  newer or older, after asking. It refuses when this copy has commits not on GitHub, is not
  on `master`, or would overwrite changes not committed. Click it again to turn it off;
  *Update* then follows the version tags again.
- **Restart:** `⚙` → *Restart* (after asking) closes the window and opens a new one; the
  tabs end and resume with their conversations.
- **Send feedback:** `⚙` → *Send feedback…* opens a new GitHub issue
  (github.com/Qertile/Agent-Mission-Control/issues/new) in the default browser, already filled
  in, for someone who would not know what to write: a title, three simple questions, the
  errors of this run (whole tracebacks, a tab that could not start, a tab that quit within
  15 s with what its tool said, and the messages shown on screen), earlier runs' errors, and
  the version, system, tools and settings. The remote token, session names, what was typed
  in a tab and the home folder's name are left out. Nothing is sent until you submit it on
  GitHub; read it first, as issues are public.
- **Due date:** click a task's date (or `no due`) for a small calendar (weeks start on Sunday); the chosen day is
  written to `tasks.md` and synced to the Excel file.
- **Status:** click a task's status (or `-`) for Pending / Ongoing / Checking / Finished /
  Discard. Finished asks for the result (Enter; empty = `finished`; Esc cancels), writes
  `→ 結果 (date)：…` under the task (under each sub-item without a result), ticks it off and
  it leaves the list at once. Discard asks for the reason the same way (empty =
  `discarded`), writes it as `discarded: <reason>`, takes the task out of `tasks.md` and
  marks its rows Discarded in the Excel file.
- **Task history:** the clock at the top right of the task list shows the finished tasks
  (latest first, with their results) and the Discarded ones; click a task's Finished /
  Discarded for *Restore → Pending*. Restoring a finished task drops the result lines its
  finishing added (dated its finish day); restoring a Discarded one drops the reason.
- **Chat box:** the box under the task list types what you enter into the `Task Reminder`
  tab and submits it (Shift+Enter for a new line). With no `Task Reminder` yet, the first
  send adds one to `agents.json` and opens its tab, with the `⚙` → *Default AI* tool (the
  same goes for `Session Manager`, whose
  ListAgents and SendMessage exist only in Claude Code).

## Daily Summary

| Job | When | What it does |
|---|---|---|
| Claude Daily Review | weekdays 09:30 | Opens a terminal and asks you, one at a time, about each open item in the latest report. |
| Claude Daily Summary | weekdays 19:00 | Reads the day's Claude sessions in the work folder and writes `Daily Summary\Reports\<date>.md`. |
| Claude Weekly Summary | Fridays 19:30 | Combines the week's daily reports into one weekly report. |

Register all three:
```
powershell -ExecutionPolicy Bypass -File "Agent-Mission-Control\Daily Summary\setup-schedule.ps1"
```

The jobs run unattended. To give them their own Claude login, put an OAuth token in
`Daily Summary\oauth-token.txt` (one line, nothing else); without that file they use the
device's normal Claude login. Keep that file private: do not copy it to other devices
or commit it (`.gitignore` already excludes it).

Optional notes source: the daily summary also reads `<work folder>\Obsidian Vault\MyNotes\<date>.md`
when that file exists and contains the tag `#work`.

## License

MIT: see [`LICENSE`](LICENSE). You may use, copy, change and share Agent Mission Control,
also commercially, as long as the copyright notice stays with it. Two parts keep their own
licenses: xterm.js (`Session HUD/web/vendor/LICENSE-xterm.txt`, MIT) and the Relax mode
pictures made from Kenney's and Quaternius' kits (`Session HUD/web/relax/LICENSE.txt`, CC0).

---

# Agent Mission Control（繁體中文）

在 Windows 和 Linux 上同時執行多個 Claude Code session 的工具組。

| 資料夾 | 功能 |
|---|---|
| `Agents Launcher` | 啟動 Agent Mission Control 視窗，由它在視窗內把 Claude Code session 開成分頁，每個分頁各自接回固定的 session。 |
| `Session HUD` | Agent Mission Control 視窗（`amc_web.py`）：任務清單、各 session 的即時狀態與 60 秒活動圖、5 小時／每週的 token 用量，以及每個 session 一個終端機分頁。 |
| `Task Manager` | 任務清單（`tasks.md`）與任務歷史（`TaskDatabase.xlsx`），另有可選的平日 09:30 提醒彈窗。 |

Windows 和 Linux 版放在同一個分支 `master`：兩個平台的檔案並排放在同樣的資料夾裡
（對照表見英文的 [Linux](#linux) 一節），沒有另外的 Linux 分支。

## 版本

| Tag | 內容 |
|---|---|
| `v5.8.1`（目前） | `v5.8.0` 再加上修正：⚙ → *Update* 遇到這台有檔案擋到新版本時，不會再只停在「Aborting」，那些檔案會搬到 `.update-backup/`（issue #7）。詳見 `CHANGELOG.md`。 |
| `v5.8.0` | `v5.7.0` 再加上：⚙ → Show 可以分別顯示或隱藏 Tasks、Connection、Session Monitor 和 Sessions，切換時選單不會關掉。詳見 `CHANGELOG.md`。 |
| `v5.7.0` | `v5.6.0` 再加上：⚙ → Remote Access 改成總覽加各自一頁、選單可以捲動，Tasks 上方的連線圖收成一行，雙擊某台電腦就打開它的遠端桌面。詳見 `CHANGELOG.md`。 |
| `v5.6.0` | `v5.5.0` 再加上：電腦群組（⚙ → Remote Access → Groups：邀請、Allow / Deny、`peer_send.py "<電腦>/<分頁>"`），Tasks 上方每台電腦各一行連線圖，以及 Windows 11 不再跳出 agy 視窗（issue #6，改經由 `conhost.exe`）。詳見 `CHANGELOG.md`。 |
| `v5.5.0` | `v5.4.1` 再加上：⚙ → Remote Access 會記住連過的電腦（Tailscale 和藍牙），列出名稱，按 *Use* 切換、*Forget* 刪除，位址和 token 只要輸入一次；`bt_send.py` 改名為 `peer_send.py`（舊名仍可用）。詳見 `CHANGELOG.md`。 |
| `v5.4.1` | `v5.4.0` 再加上：Windows 上不再跳出 agy 視窗，AMC 呼叫 agy 改在一個不會顯示的桌面上執行（issue #6）。詳見 `CHANGELOG.md`。 |
| `v5.4.0` | `v5.3.0` 再加上：遠端桌面的下載按鈕（從那台的資料夾挑檔案，或把資料夾打包成 zip，可照名稱或時間排序）、藍牙備援的 *Clear*，以及 Windows 上 `agy models` 改在隱藏的 console 執行（issue #6）。詳見 `CHANGELOG.md`。 |
| `v5.3.0` | `v5.2.1` 再加上：Windows 的 `uninstall.bat`；即使其他軟體把 HOME 改到別處，Claude Code 也會裝在使用者資料夾；只設 Tailscale 時也顯示 Tasks 上方的連線圖；切換分頁的手勢不再把剪貼簿貼進終端機。詳見 `CHANGELOG.md`。 |
| `v5.2.1` | `v5.2.0` 再加上：Tasks 上方的連線圖會標出最近一則訊息走的是 Tailscale 還是藍牙。詳見 `CHANGELOG.md`。 |
| `v5.2.0` | `v5.1.0` 再加上：在 `⚙` → *Remote Access* 設定藍牙備援（對方的位址和頻道），跟 Tailscale 的設定分開。詳見 `CHANGELOG.md`。 |
| `v5.1.0` | `v5.0.0` 再加上：`bt_send.py` 先走 Tailscale、連不上才走藍牙（對方的位址和 token 在 `⚙` → *Remote Access* 設定），以及按住右鍵滾滾輪切換分頁（跟 Vivaldi 一樣）。詳見 `CHANGELOG.md`。 |
| `v5.0.0` | `v4.22.1` 再加上：兩台電腦的 AMC 透過藍牙互傳訊息：`Session HUD/bt_send.py "<對方的分頁>" "<訊息>"`，回覆也從同一條路傳回來；Tasks 上方會畫出連線狀態。詳見 `CHANGELOG.md`。 |
| `v4.22.1` | `v4.22.0` 再加上：Windows 上每次讀 Antigravity 用量不再留下 `conhost.exe`；AMC 每次執行 agy 都會寫進 `amc-web.log`。詳見 `CHANGELOG.md`。 |
| `v4.22.0` | `v4.21.0` 再加上背景幻燈片的 *Shuffle*：隨機播放，每輪每張各一次。詳見 `CHANGELOG.md`。 |
| `v4.21.0` | `v4.20.0` 再加上：資料夾幻燈片當背景（每 1 到 60 分鐘換一張）、Session Monitor 右鍵選單的 *Hibernate*（可多選；對在跑的 session 按 *Terminate* 會先問一次），以及休眠的分頁會藏起來。詳見 `CHANGELOG.md`。 |
| `v4.20.0` | `v4.19.2` 再加上自訂背景圖片：⚙ → *Theme ▸* → *Background image…*，可調鋪法、大小和透明度。詳見 `CHANGELOG.md`。 |
| `v4.19.2` | `v4.19.1` 再加上 Relax mode 的修正：Windows 上換天氣時地圖不會再蒙上一層綠；session 的小人不會再站在城牆上。詳見 `CHANGELOG.md`。 |
| `v4.19.1` | `v4.19.0` 再加上 Relax mode 的修正：Windows 上 WebView2 把地圖畫面清空時會重畫、遺失的畫布會重建；所有系統都關掉沿街散步（有它時 WebKitGTK 會當掉），Linux 上 CPU 用量也少很多；縮到最小時看得到每個 session；網頁程序結束後頁面會重新載入。詳見 `CHANGELOG.md`。 |
| `v4.19.0` | `v4.18.5` 再加上自訂配色：⚙ → *Theme ▸* → *Edit colours…* 可以從任一主題出發，一個一個顏色改，做成 *Custom* 主題。詳見 `CHANGELOG.md`。 |
| `v4.18.5` | `v4.18.4` 再加上修正：Windows 上 Relax mode 營地地圖空白；畫面外的畫布改放在記憶體，不放顯示卡。詳見 `CHANGELOG.md`。 |
| `v4.18.4` | `v4.18.3` 再加上修正：中文版 Windows 上，開發者模式的 ⚙ → *Update* 不會再一直停在 *reading GitHub…*。詳見 `CHANGELOG.md`。 |
| `v4.18.3` | `v4.18.2` 再加上：⚙ → *Send feedback…* 會列出 Relax mode 各張畫布的大小和正中間的顏色，用來查 Windows 上營地地圖空白的原因。詳見 `CHANGELOG.md`。 |
| `v4.18.2` | `v4.18.1` 再加上：Relax mode 畫圖（或第一次更新、讀工作清單）出錯時，錯誤和它的檔案、行號會列在 ⚙ → *Send feedback…* 裡。詳見 `CHANGELOG.md`。 |
| `v4.18.1` | `v4.18.0` 再加上修正：Relax mode 在村莊、城鎮階段又畫得出營地了；Relax mode 畫圖出錯時，頁面（Session Monitor、工作清單）也會照常更新。詳見 `CHANGELOG.md`。 |
| `v4.18.0` | `v4.17.1` 再加上：Relax mode 裡閒置 session 的小人沿著街道逛整個營地，走到建築後面會被擋住；休眠的 session 不亮燈，狀態用淡紫色。詳見 `CHANGELOG.md`。 |
| `v4.17.1` | `v4.17.0` 再加上：工作清單的到期日月曆改成每週從週日開始。詳見 `CHANGELOG.md`。 |
| `v4.17.0` | `v4.16.1` 再加上 `Session HUD/amc_send.py`：session 可以傳訊息給休眠中的分頁（SendMessage 看不到它），AMC 會叫醒它並把訊息打進去。詳見 `CHANGELOG.md`。 |
| `v4.16.1` | `v4.16.0` 再加上：背景還有指令在跑的 session 不會休眠；右鍵選單的 *Keep awake* 可以讓某個 session（例如在跑 `/loop` 或提醒的）永遠不休眠。詳見 `CHANGELOG.md`。 |
| `v4.16.0` | `v4.15.1` 再加上：分頁休眠，session 閒置 30 分鐘就結束它的程式、釋放記憶體（約 150 MB），點分頁就叫醒並接回同一段對話；Windows 上讀 Antigravity 用量或關掉分頁時，不再留下 `conhost.exe`。詳見 `CHANGELOG.md`。 |
| `v4.15.1` | `v4.15.0` 再加上：Relax mode 的城牆只圍離廣場最近的 5 個 session，營地放大填滿視窗、天空變少，海灣大約大 10%。詳見 `CHANGELOG.md`。 |
| `v4.15.0` | `v4.14.2` 再加上：Relax mode 左下角的海灣，和隨營地長大的碼頭（木造，之後是有倉庫的石砌碼頭，大都會是有郵輪和貨櫃船的水泥碼頭）。詳見 `CHANGELOG.md`。 |
| `v4.14.2` | `v4.14.1` 再加上：Relax mode 的視角更低、遠近更明顯，畫面裡的天空變少。詳見 `CHANGELOG.md`。 |
| `v4.14.1` | `v4.14.0` 再加上 Relax mode 的 ✥ *Rearrange* 按鈕：只有按下後才能移動建築，↺ *Reset all* 全部放回原位。詳見 `CHANGELOG.md`。 |
| `v4.14.0` | `v4.13.0` 再加上：Relax mode 裡可以拖曳移動 session 的建築（右鍵 → *Reset place* 放回原位）、有棧橋和停泊帆船的碼頭、河上的船、城市時期改名為 Medieval City，並修正城牆壓在河上和啟動時營地沒有建築的問題。詳見 `CHANGELOG.md`。 |
| `v4.13.0` | `v4.12.0` 再加上：小鎮有一圈帶門的木柵欄，大都會保留舊城牆完整的城門，以及幾段殘破的牆和塔。詳見 `CHANGELOG.md`。 |
| `v4.12.0` | `v4.11.3` 再加上 Relax mode 城市的改造：在建築之間繞一圈有城門和塔樓的石牆、石板街道、session 建築圍著噴水池，以及中世紀風格的提燈。詳見 `CHANGELOG.md`。 |
| `v4.11.3` | `v4.11.2` 再加上：再次切到 Relax mode 時，立刻顯示上次的畫面。詳見 `CHANGELOG.md`。 |
| `v4.11.2` | `v4.11.1` 再加上：Relax mode 的煙火不會每次啟動都放。詳見 `CHANGELOG.md`。 |
| `v4.11.1` | `v4.11.0` 再加上：0% 的限制不顯示用量，全部是 0% 的工具整段不顯示。詳見 `CHANGELOG.md`。 |
| `v4.11.0` | `v4.10.1` 再加上：終端機字體大小（⚙ 或 Ctrl+Shift+=／-），以及可以調整用量和停靠的 Session Monitor 高度的分隔條。詳見 `CHANGELOG.md`。 |
| `v4.10.1` | `v4.10.0` 加上 MIT 授權（`LICENSE`）。詳見 `CHANGELOG.md`。 |
| `v4.10.0` | `v4.9.0` 再加上：*Send feedback…* 會先填好 GitHub issue：要回答的問題、這次執行的錯誤，以及版本、系統和設定，不含私人資料。詳見 `CHANGELOG.md`。 |
| `v4.9.0` | `v4.8.0` 再加上：兩個 ⓘ 都開時，精簡的 Session Monitor 移到任務清單下面；長條對齊、每個 session 一行。詳見 `CHANGELOG.md`。 |
| `v4.8.0` | `v4.7.1` 再加上：ⓘ 按鈕可以讓用量只顯示短長條、Session 清單只顯示名稱、活動曲線和狀態，活動曲線也變短。詳見 `CHANGELOG.md`。 |
| `v4.7.1` | `v4.7.0` 再加上：Session 欄的名字使用整欄寬度，活動曲線改成名字下面的細條。詳見 `CHANGELOG.md`。 |
| `v4.7.0` | `v4.6.0` 再加上：整理過的 ⚙ 選單，*Session Monitor* 移到自己的 Show 群組（Relax 時變灰），開關用 ☑/☐、二選一用 ✓。詳見 `CHANGELOG.md`。 |
| `v4.6.0` | `v4.5.0` 再加上：Relax mode 的名字改放在和任務看板同色的小木牌上。詳見 `CHANGELOG.md`。 |
| `v4.5.0` | 內容和 `v4.4.2` 相同，以 `v4.5.0` 發布：Session 清單多選、可隱藏的 Session Monitor 欄、開發者模式，以及 Windows 不再洩漏 conhost。詳見 `CHANGELOG.md`。 |
| `v4.4.2` | `v4.4.1` 再加上：Session 清單可以多選（Ctrl+點、Shift+點），一次複製或結束多個 session。詳見 `CHANGELOG.md`。 |
| `v4.4.1` | `v4.4.0` 再加上：⚙ → *Session Monitor* 可以隱藏那一欄；Windows 上每 10 分鐘讀一次 Antigravity 用量時，不再留下一個 `conhost.exe`。詳見 `CHANGELOG.md`。 |
| `v4.4.0` | `v4.3.0` 再加上 ⚙ → *Developer mode*（先確認警告）：*Update* 可以選 GitHub `master` 上任何一個 commit，包括還沒發布成版本的。詳見 `CHANGELOG.md`。 |
| `v4.3.0` | `v4.2.1` 再加上 Relax mode 的季節（依日期：春天開花、秋天變色、冬天樹上積雪），以及營地升到新時期時放煙火。詳見 `CHANGELOG.md`。 |
| `v4.2.1` | `v4.2` 再加上 Relax mode 的修正：session 很多時建築不再疊在一起，每一棟都能雙擊。詳見 `CHANGELOG.md`。 |
| `v4.2` | `v4.1.2` 再加上 Relax mode 的天氣：晴、多雲、雨、霧，冬天會下雪並在地上積雪，每種持續 10 到 20 分鐘，換的時候花 3 分鐘淡入。詳見 `CHANGELOG.md`。 |
| `v4.1.2` | `v4.1.1` 再加上 Relax mode 的修正：城市的窗戶晚上會亮，牧場前排的籬笆會擋在動物前面。詳見 `CHANGELOG.md`。 |
| `v4.1.1` | `v4.1` 再加上 Relax mode 的動物：部落有野生動物，從村莊起牛和馬養在有籬笆的牧場（城市的在城牆外），城市和大都會有狗；小人和動物也有影子。詳見 `CHANGELOG.md`。 |
| `v4.1` | `v4.0.2` 再加上：Relax mode 的營地改成透視，遠處變窄、越遠越朦朧、每樣東西照自己的輪廓投下影子，預設視角框住有建築的範圍；session 的建築改成各種行業（鐵匠鋪、教堂、酒館等），後面配小建築組成建築群；地圖兩側外面有丘陵和樹林。詳見 `CHANGELOG.md`。 |
| `v4.0.2` | `v4.0.1` 再加上 Relax mode 的新景色：兩排連綿的山脈且山頂有積雪、有雲的天空、長滿樹的丘陵，草地上還有池塘、樹林和野花。詳見 `CHANGELOG.md`。 |
| `v4.0.1` | `v4.0` 再加上 Relax mode 的修正：建築的門朝向旁邊的路、路燈從城市才開始出現（提燈，到大都會換成現代路燈），營地旁的分隔條又能拖曳調整寬度。詳見 `CHANGELOG.md`。 |
| `v4.0` | `v3.5.18` 再加上：全新的 Relax mode 營地，有河流和山的地形、可用滾輪縮放的固定地圖、六個時代直到超級都市、session 忙碌時建築顯示施工中，以及天黑後營地不再被蓋住。詳見 `CHANGELOG.md`。 |
| `v3.5.18` | `v3.5.17` 再加上：*Update* 重開後跳出一次視窗，列出這次更新的內容。詳見 `CHANGELOG.md`。 |
| `v3.5.17` | `v3.5.16` 再加上：Relax mode 的營地從部落長成城市、看板上的到期日和歷史紀錄、日夜變化；Cross-check 的追問會顯示問了什麼；終端機裡的路徑和網址點一下就能開；*Update* 只更新到有 tag 的版本。詳見 `CHANGELOG.md`。 |
| `v3.5.16` | `v3.5.15` 再加上：取回檔案（手機 *Chat* 訊息和遠端桌面終端機裡的完整路徑可以點擊下載，手機另有 *⬇*），以及遠端桌面的 *📎* 上傳按鈕。詳見 `CHANGELOG.md`。 |
| `v3.5.15` | `v3.5.14` 再加上：拖進遠端桌面終端機的檔案會上傳到跑 AMC 的電腦（顯示進度），上傳上限改為 500 MB（手機和遠端桌面）。詳見 `CHANGELOG.md`。 |
| `v3.5.14` | `v3.5.13` 再加上：遠端桌面的終端機大小改由最後操作（點一下或按鍵）的視窗決定。詳見 `CHANGELOG.md`。 |
| `v3.5.13` | `v3.5.12` 再加上：⚙ → *Accounts ▸* 移到第二層。詳見 `CHANGELOG.md`。 |
| `v3.5.12` | `v3.5.11` 再加上：手機頁的 *Tasks* 和 *+*（開新 session），以及 ⚙ → *Restart*。詳見 `CHANGELOG.md`。 |
| `v3.5.11` | `v3.5.10` 再加上：⚙ → *Remote Access AMC ▸* 每個網址下面有 *▦ Show as QR code*；⚙ → *Send feedback…* 改成開 GitHub 的新 issue，不再寄信。詳見 `CHANGELOG.md`。 |
| `v3.5.10` | `v3.5.9` 再加上：沒安裝 Claude Code 時，用量面板和手機頁不顯示 Claude 的數字和圓餅圖。詳見 `CHANGELOG.md`。 |
| `v3.5.9` | `v3.5.8` 再加上：Windows 釘選到工作列時顯示 Agent Mission Control 的圖示，並透過啟動程式開啟（不再是 Python）。詳見 `CHANGELOG.md`。 |
| `v3.5.8` | `v3.5.7` 再加上：手機頁的 *Chat* 按鈕在 Antigravity session 上變灰，按下會說明原因。詳見 `CHANGELOG.md`。 |
| `v3.5.7` | `v3.5.6` 再加上：⚙ → *Remote Access AMC ▸* 的 *New token…*（舊網址立刻失效），以及不要外流網址的警告。詳見 `CHANGELOG.md`。 |
| `v3.5.6` | `v3.5.5` 再加上：`+` → *History* 可刪除 Cross-check 討論。詳見 `CHANGELOG.md`。 |
| `v3.5.5` | `v3.5.4` 再加上：同名 session 可確認後取代、`+` → *History* 可刪除已關閉的 session。詳見 `CHANGELOG.md`。 |
| `v3.5.4` | `v3.5.3` 再加上：Windows 上 *Update* 後真的會自動重開。詳見 `CHANGELOG.md`。 |
| `v3.5.3` | `v3.5.2` 再加上：⚙ → Accounts 的 *Agy · Switch…*、⚙ 最下面顯示版本，以及 Linux 上只複製檔案連結（或 GTK 讀不到）的截圖也能貼上。詳見 `CHANGELOG.md`。 |
| `v3.5.2` | `v3.5.1` 再加上：⚙ → *Remote Access AMC ▸*（引導設定 Tailscale，最後給手機和遠端桌面的網址）、*Theme ▸* 和 *Default AI ▸* 移到第二層、`+` 選單改成 *New Agy session…*。詳見 `CHANGELOG.md`。 |
| `v3.5.1` | `v3.5` 再加上：*Update*（先確認，有新版就自動重開；不是 git clone 的資料夾也能用）、Windows 上從 `+` 安裝工具能正常執行、安裝和登入失敗時顯示原因。詳見 `CHANGELOG.md`。 |
| `v3.5` | `v3.4` 再加上：換 Default AI 時可把 Task Reminder 和 Session Manager 一起換過去（會先問），新分頁先讀最近 50 則對話；手機 Chat 頁能讀 Codex 0.16x 的對話紀錄。詳見 `CHANGELOG.md`。 |
| `v3.4` | `v3.3` 再加上從 `+` 安裝沒裝的 AI 工具：*New … session… (install)* 會在分頁裡執行 Claude Code、Codex 或 Antigravity 官方的安裝程式。詳見 `CHANGELOG.md`。 |
| `v3.3` | `v3.2` 再加上 ⚙ → *Accounts*：顯示各工具登入的帳號，*Switch…* 登出再登入另一個帳號（Claude Code、Codex）。詳見 `CHANGELOG.md`。 |
| `v3.2` | `v3.1` 再加上：⚙ → *Default AI*（Task Reminder 和 Session Manager 用哪個 AI 建立），以及 *Update from GitHub* 在沒有 git 時先幫你裝。詳見 `CHANGELOG.md`。 |
| `v3.1` | `v3.0` 再加上：Codex session 也能 fork（`codex fork`）；沒裝 Claude Code 時，Session Manager 和 Task Reminder 改用 Codex 或 Antigravity；`+` 選單改成 *New Claude session…*；⚙ → *Update from GitHub* 和 *Send feedback…*。詳見 `CHANGELOG.md`。 |
| `v3.0` | `v2.7` 再加上新電腦的安裝：`install.bat` 和 `install.sh` 會問要不要幫你裝缺的東西（Claude Code、Python 3 與模組、ImportExcel、字型）；Claude Code、Codex、Antigravity 都改成選用，至少裝一個即可。詳見 `CHANGELOG.md`。 |
| `v2.7` | `v2.6.1` 再加上 Relax 模式：Tasks 和 Sessions 兩欄換成營地，每個 session 一棟隨訊息數長大的建築，小人依狀態動作，Cross-check 是營火，上方有任務公告板和 Stamina（⚙ → *Layout* → *Relax*）。詳見 `CHANGELOG.md`。 |
| `v2.6.1` | `v2.6` 再加上 fork Claude session（右鍵 → *Fork…*，或 `+` → *Fork session…*）；在 Claude 或 Codex 分頁點一下又能直接打字。詳見 `CHANGELOG.md`。 |
| `v2.6` | `v2.5` 再加上釘選訊息（桌面版、遠端桌面、手機）；在 Claude 和 Codex 分頁拖曳選取文字；從手機上傳檔案；手機 Chat 顯示有選項的提問（加 hook 後連等待中的也會顯示）；手機上的 Markdown 表格畫成表格。詳見 `CHANGELOG.md`。 |
| `v2.5` | `v2.4.1` 再加上遠端桌面（透過 Tailscale 在另一台電腦的瀏覽器打開整個視窗），以及 Cross-check 的兩個字數上限（回覆 200、結論 500）。詳見 `CHANGELOG.md`。 |
| `v2.4.1` | `v2.4` 再加上手機頁顯示各工具的用量；在分頁上按右鍵也有 session 選單；Cross-check 預設勾選有安裝的 Codex；Windows 上讀 `agy models` 時不再閃出主控台視窗。詳見 `CHANGELOG.md`。 |
| `v2.4` | `v2.3` 再加上透過 Tailscale 的手機頁（session 清單、對話或終端機畫面、按鍵、輸入框）；從剪貼簿貼上圖片；任務的結果、歷史和丟棄；在 session 清單拖曳調整順序；名稱全面改成 Agent Mission Control。詳見 `CHANGELOG.md`。 |
| `v2.3` | `v2.2` 再加上 Cross-check：Claude、Codex、Antigravity 在 `⚖` 分頁裡討論或審查同一個問題，最後整理；追問會附結論；session 清單顯示所有模型的 token 總數；結論可用 *Send to…* 送進 session 分頁。詳見 `CHANGELOG.md`。 |
| `v2.2` | `v2.1` 再加上：主題（`⚙`）、Antigravity（`agy`）分頁、用量面板依工具分段（Claude、Codex、Antigravity）並顯示各自的週重置時間、busy 分頁的圓點會閃、工作列圖示，以及 `+` `⇔` `⚙` 固定在分頁列右邊。詳見 `CHANGELOG.md`。 |
| `v2.1` | `v2.0` 再加上：每個 session 可選模型、Codex 分頁、像 VS Code 的窗格（把分頁拖到窗格邊緣來分割、拖曳分頁排順序）、檔案拖到窗格會打出路徑、Ctrl+Tab 切換分頁。詳見 `CHANGELOG.md`。 |
| `v2.0` | 單一 Agent Mission Control 視窗（`amc_web.py`，pywebview 加 xterm.js），裡面有任務清單、Session Monitor，每個 session 一個終端機分頁；Windows 和 Linux 用同一份程式。Agents Launcher 只負責啟動這個視窗。 |
| `v1.0` | 舊的做法：每個 session 開在各自的終端機分頁（Windows Terminal；Linux 上是 GNOME Terminal 加 tmux），旁邊另有一個 HUD 視窗（`show-session-hud.ps1`／`mission_control.py`）。用 `git checkout v1.0` 可以拿回來。 |

你自己的清單和設定——`agents.json`、`Session HUD/hud-config.json`、
`Task Manager/tasks.md`、`Task Manager/TaskDatabase.xlsx`——不放在 git 裡
（`.gitignore`）。安裝程式第一次執行時，會從各自的 `*.template.*` 範本建立，之後
不會再覆蓋，所以 `git pull` 不會動到你的檔案。

## 需求

- Windows 10 或 11
- 下面三個 AI 工具至少要有一個（安裝程式會問要不要幫你裝 Claude Code）：
- Claude Code CLI，且 `claude` 在 PATH 中（排程的每日／每週摘要也需要它）
- 選用，給 Codex 分頁用：Codex CLI，且 `codex` 在 PATH 中（`npm install -g @openai/codex`，
  需要 Node.js），並用 `codex login` 登入
- 選用，給 Antigravity 分頁用：Antigravity CLI，且 `agy` 在 PATH 中，並已登入
- Python 3 在 PATH 中，並裝好 `pywebview`、`pywinpty`、`openpyxl` 模組：
  `python -m pip install -U pywebview pywinpty openpyxl typing_extensions`
  （Python 3.7 要裝新版 `typing_extensions`，否則 pywebview 會出現
  `cannot import name 'Unpack'`）
- PowerShell 模組 ImportExcel，用於任務狀態與 Excel 同步：
  `Install-Module ImportExcel -Scope CurrentUser`
- 字型 DejaVu Sans Mono（HUD 使用的字型）

## 安裝步驟

1. 把 `Agent-Mission-Control` 資料夾複製到你希望 Claude session 工作的資料夾裡。
   它的上一層資料夾就是每個分頁的工作目錄。
2. 雙擊 `install.bat`。它會檢查工具需要的程式（Claude Code、Python 3 與它的模組、
   ImportExcel 模組、DejaVu Sans Mono 字型），缺的會一項一項問要不要幫你裝，只裝給
   目前的使用者、不需要系統管理員（Claude Code 用 Anthropic 官方安裝程式、Python 3.12
   從 python.org、字型從 DejaVu 的 GitHub）。若還沒有 `agents.json`、
   `hud-config.json`、`tasks.md`、`TaskDatabase.xlsx`，就從範本建立，接著在桌面建立
   **Agent Mission Control** 捷徑，並詢問要註冊哪些排程。不會把檔案複製到別處，工具直接
   從這個資料夾執行；資料夾搬家後再執行一次即可。
3. 在 `agents.json` 列出你的分頁（一開始已有一筆 `Session Manager`；沒裝 Claude Code
   時一開始是空的，用 `+` 新增 Codex 或 Antigravity 分頁）：每個
   Claude Code session 一筆，包含名稱和固定的 session id（用
   `powershell -c "[guid]::NewGuid()"` 產生）。Agent Mission Control 依這個順序、用這些
   名稱顯示。可選的 `"model"`（例如 `"sonnet"`）會以 `--model` 傳入，可用 session
   清單右鍵的 *Model* 設定。Codex session 會有 `"tool": "codex"`，Codex 建立好之後
   還會有 `"thread"`（見 *Codex 分頁*）；`+` → *New Codex session…* 會自動寫入這兩個欄位。Antigravity session 會有 `"tool": "agy"`，agy 建立好對話後還會有 `"conversation"`（見 *Antigravity 分頁*）。（`"window"` 是舊 launcher 的 Windows Terminal 視窗編號，
   已不再使用。）
4. 選用：在 Agent Mission Control 的工作列按鈕上按右鍵 → *釘選到工作列*。釘選會顯示它的圖示，
   並透過啟動程式開啟。`v3.5.9` 以前釘選的會是 Python 圖示：取消釘選後再釘一次。

**解除安裝（Windows）**：先關掉 Agent Mission Control，再雙擊 `uninstall.bat`。它會列出要移除的項目，
問一次（輸入 `yes` 才繼續）：桌面捷徑、`install.bat` 註冊的排程、暫存檔（`%TEMP%\amc-*`），以及這個資料夾
和裡面你自己的檔案（`agents.json`、設定、任務、釘選、報告），刪了就救不回來。Claude Code、Codex、
Antigravity、Python 與模組、ImportExcel、字型和 AI 工具的對話紀錄會保留，因為其他程式可能也在用。

## 設定

- `Session HUD\hud-config.json`：
  - 用量面板的 CLAUDE 段只在有安裝 Claude Code 時顯示。
  - 兩個圓餅圖顯示的是帳號本身的 5 小時／每週用量——跟 Claude app 和 `/usage`
    同一個百分比，涵蓋所有用這個帳號登入的機器——每分鐘用 Claude Code 存在
    `%USERPROFILE%\.claude\.credentials.json` 的 token 向 Anthropic 的用量 endpoint
    讀一次（token 不會送去別處、不會顯示）。
  - `costCap5h`：抓不到時的備援——每個 5 小時區段的額度，單位是以 API 牌價換算的
    美元，由本機的 transcript 估算（左邊的圓餅圖）。
  - `costCapWeek`：每週的備援額度，單位相同（右邊的圓餅圖）。
  - `weekResetWeekday` / `weekResetHour`：每週額度重置的時間
    （weekday 0 = 星期一 … 4 = 星期五；hour 0–23）。
  - `modelPrices`（可選）：覆寫或新增模型牌價，單位為每百萬 token 美元，格式
    `[輸入, 輸出, cache write, cache read]`，例如 `"opus-5-5": [4, 20, 5, 0.2]`。
    內建已有 Opus 5.5／5、Sonnet 5.5／5、Haiku 5.5 的價格；其他模型以 Sonnet 價格計算。

## 手機

預設關閉。開啟後，Agent Mission Control 會提供一個手機頁：列出執行中的 session，
可以看每個 session 的對話或終端機畫面，也能輸入文字給它。

- **引導設定：** `⚙` → *Remote Access AMC ▸* 會一步步帶你做：*Install Tailscale*（在分頁裡跑
  官方安裝程式）、*Log in to Tailscale*（`tailscale up`）、*Turn on remote access*（在
  `hud-config.json` 產生新 token 並開啟 8771 遠端桌面，立刻開始提供），最後顯示兩個網址：
  `http://<Tailscale 位址>:8770/#t=<token>`（手機）和 `…:8771/#t=<token>`（遠端桌面），點一下
  就複製，或按網址下面的 *▦ Show as QR code* 顯示 QR code 給手機相機掃（再按一次收起來）。在另一台裝置上裝好 Tailscale、登入同一個帳號，再貼上網址即可。網址不要給別人：
  拿到網址又連得到你 Tailscale 網路的人，就能透過 AI session 控制這台電腦。*New token…*（會先
  確認）會換一組新的 token，舊網址立刻失效。
- **手動開啟：** 在 `Session HUD/hud-config.json` 加上 `"remote": {"token": "<一串夠長的亂碼>"}`，
  重開 Agent Mission Control。刪掉這段就關閉。
- **網路：** 只在這台電腦的 [Tailscale](https://tailscale.com) 位址（`tailscale ip -4`）
  的 8770 port 上提供，所以只有登入同一個 Tailscale 帳號的裝置連得到，連線有加密。
  電腦和手機都要裝 Tailscale 並登入同一個帳號。Tailscale 連上後 30 秒內就會開始提供。
  這段設定裡的 `"host"` 和 `"port"` 可以改位址和 port。
- **打開：** 第一次用 `http://<Tailscale 位址>:8770/#t=<token>`。手機會記住 token，
  並從網址拿掉，之後只要開 `http://<Tailscale 位址>:8770/`（可以加到主畫面）。
  沒有帶 token 的要求一律回 403。
- **用量：** 每個工具一行，顯示各限制的已用百分比，和用量面板的數字相同：Claude 的
  `5H` 和 `WEEK`、Codex 的各個週期、Antigravity 的各模型群組。工具有數字後才顯示
  （Antigravity 要 `agents.json` 裡有 agy session 才會顯示）。
- **上方清單：** 列出執行中的 session 和狀態；已關閉的放在 *History*，選了就會打開它，
  和桌面版的 `+` → *History* 一樣。
- **Chat / Term：** *Chat*（預設）只顯示你打的訊息和回答，不顯示工具呼叫和思考過程
  （Claude 和 Codex）；session 忙的時候，最下面有一行閃爍的 *thinking…*；Markdown 表格畫成表格，比螢幕寬時只有那張表格能左右滑。*Term* 顯示那個分頁的終端機畫面，大小和桌面版相同；要看權限詢問
  時切到這裡。Antigravity 的對話以二進位格式儲存，所以只有 *Term*。A− / A+ 調整字的大小。
- **有選項的提問**（Claude 的 AskUserQuestion）會在 *Chat* 顯示成 `❓` 加編號選項，
  回答顯示成 `✅ …`。等待回答時 Claude Code 還沒把提問寫進對話紀錄；要在這時就從
  *Chat* 看到（最下面加框顯示，用數字鍵回答），在 `~/.claude/settings.json` 加上這兩條
  hook（每台電腦各自設定；Windows 用 `python`）。沒加的話，到 *Term* 回答。
  ```json
  "hooks": {
    "PreToolUse":  [{"matcher": "AskUserQuestion", "hooks": [{"type": "command", "command": "python3 \"<repo>/Session HUD/ask_hook.py\""}]}],
    "PostToolUse": [{"matcher": "AskUserQuestion", "hooks": [{"type": "command", "command": "python3 \"<repo>/Session HUD/ask_hook.py\""}]}]
  }
  ```
  hook 把等待中的提問存在 `<temp>/amc-ask/<session id>.json`，回答後刪掉；它一律以 0
  結束，不會擋住提問。
- **按鍵：** `1 2 3 ↑ ↓ ⌫ Enter Esc ⇧Tab` 直接打進 session，足夠回答權限詢問。
  權限詢問在桌面版的分頁上也照常顯示。
- **輸入框：** *Send* 把文字打進 session 並送出，和在桌面版打字一樣。
- **📎 檔案：** 選照片或檔案（每個最多 500 MB），存到這台電腦的
  `<temp>/amc-paste/phone-<時間>-<檔名>`，路徑會加進輸入框，讓 Claude 或 Codex 讀取。
- **⬇ 取回檔案：** *Chat* 訊息裡這台電腦的完整路徑（`C:\...`、`/a/b/...`、`~/...`，或用反引號包住、
  含空格的路徑）會變成連結，點一下檔案就下載到手機（每個最多 500 MB，下方顯示進度）。📎 旁邊的 *⬇*
  可以直接輸入路徑，給 *Term* 畫面裡看到的路徑用。Agent Mission Control 在這台讀得到的檔案都能這樣取得，
  所以網址和 token 不要給別人。
- **網址連結：** *Chat* 訊息裡的 `http://` 或 `https://` 網址是連結，點一下用手機瀏覽器開啟。*Term* 畫面裡不是連結。
- **📌 釘選：** 在 *Chat* 點一則訊息，再按 *📌 Pin*。這個 session 的釘選顯示在對話上方
  一行（`📌 2 · <最新一則>`），點它展開清單，`×` 取消釘選。和桌面版是同一份。
- **+ 新 session：** 選電腦上有裝的 AI 工具（預設選 Default AI），輸入名稱後按 *Create*，
  頁面會切過去。名稱重複時會先問要不要取代。沒裝的工具要從桌面版的 `+` 安裝。
- **Tasks：** 用桌面版的任務清單取代 session 畫面。到期日和狀態可以直接改（*Finished* 和
  *Discard* 會先問結果或原因），*History* 列出已完成和已捨棄的任務，可按 *Restore* 還原，
  最下面的輸入框會送給 Task Reminder（回覆在它的 session 裡）。桌面版的清單會立刻更新。

## 遠端桌面

在另一台電腦的瀏覽器裡打開整個 Agent Mission Control 視窗，和手機頁用同一個 Tailscale
網路和 token。

- **開啟：** 在 `Session HUD/hud-config.json` 的 `"remote"` 裡加上 `"desktopPort": 8771`，
  重開 Agent Mission Control。
- **打開：** 第一次用 `http://<Tailscale 位址>:8771/#t=<token>`，之後開
  `http://<Tailscale 位址>:8771/`。另一台電腦要裝 Tailscale，登入同一個帳號。
  不保存資料的瀏覽器（無痕模式）重新整理後會再問一次 token。
- **能做什麼：** 這裡的視窗能做的都可以：任務、session 清單、用量、分頁和在裡面打字、
  各個選單。兩邊可以同時操作同一批 session。
- **終端機大小：** 兩邊打字進的是同一組終端機，大小只有一個，由最後操作的那一邊決定。在瀏覽器點一下或按鍵，
  畫面上的終端機就改成瀏覽器窗格的大小（之後在瀏覽器調整視窗也會跟著變）；在這台電腦的視窗點一下或按鍵，就改回來。
  沒在用的那一邊，排版會暫時不對，點一下就恢復。
- **檔案：** 把那台電腦的檔案拖到頁面上，或按 `+` 左邊的上傳鈕（向上的箭頭）選檔（給不接受拖放的 App 視窗用），
  會上傳到這台電腦（每個最多 500 MB，右下角顯示進度），存成 `<temp>/amc-paste/phone-<時間>-<檔名>`，
  並把它在這台的路徑打進放開位置的窗格，不在窗格上就打進目前的分頁。
- **下載：** 上傳鈕左邊的下載鈕（向下的箭頭）會打開這台電腦的資料夾（從家目錄開始；Windows 另有磁碟機選單；
  之後停在上次的位置），可選照名稱或照修改時間排序（最新的在上，會記住選擇；兩種都是資料夾在前）。點一個檔案或資料夾再按 *Download*，或雙擊檔案：會下載到那台電腦，資料夾會打包成
  `<名稱>.zip`（裡面的檔案合計最多 500 MB）。所以拿到連結的人，就能看到並取走這個使用者能讀的任何檔案。
- **終端機裡的路徑：** 這台電腦視窗的終端機裡，完整路徑也是連結，點一下用預設的 app 打開檔案（程式或腳本只打開
  所在資料夾，點擊不會執行任何東西）。路徑有空格、沒用反引號也可以：會把後面的字接上去試，先試最長的，直到檔案存在。
- **終端機裡的網址：** 終端機裡的 `http://` 或 `https://` 網址是連結（接到下一列也認得），點一下用你正在操作的電腦的預設瀏覽器開啟：
  AMC 視窗是這台，遠端桌面是那台。
- **取回檔案：** 終端機裡這台電腦的完整路徑是連結（滑鼠移上去出現底線，被終端機換行或被 AI 自己斷成兩列也認得），
  點一下檔案就下載到那台電腦（每個最多 500 MB，右下角顯示進度）。
- **不能用的：** 從這台電腦的剪貼簿貼圖片（在那台瀏覽器裡 Ctrl+V 貼圖，圖會存到這台電腦）。

## Relax 模式

Tasks 和 Sessions 兩欄可以換成一個從斜上方看的營地：⚙ → *Layout* → *Relax*（選 *Office*
換回來）。每台電腦各自記住選擇；終端機分頁不受影響。

- **每個 session 一棟建築**，散布在營地裡，名字寫在下面的小木牌上，木頭和任務看板一樣。打進 session 的訊息越多，建築
  越大：0 則是營火、1 則起是帳篷、10 則起是小木屋、50 則起是房子、200 則起是高塔
  （Antigravity 的對話讀不到，改用開著的時間，每小時算 6 則）。結束的 session 變成廢墟，
  名字在褪色的灰木牌上。
- **整個營地也會成長**，依 `agents.json` 裡所有 session 的訊息總數計算，已結束的也算：
  0 則起是部落，100 則起是村莊，500 則起是小鎮，1000 則起是中世紀城市（Medieval City），5000 則起是大都會，10000 則起
  是超級都市。路從泥土路、石板路，變成城市的石板街道和鋪石廣場，session 的建築圍著廣場的噴水池，一圈有城門
  和塔樓的石牆在建築之間繞住市中心（離廣場最近的 5 個 session 的建築，其他的在牆外；小鎮是一圈木柵欄）；再變成柏油路，舊城牆只剩城門和幾段殘破的牆與塔。城市和大都會的窗戶晚上會亮，城市的提燈會
  在地上照出一圈光。營地左上角會顯示目前的階段和下一階段的門檻。從 `agents.json` 刪除
  session 會扣掉它的訊息數，所以營地可能退回前一階段。
- **不屬於任何 session 的建築**會隨著成長出現，1000 則以前每 100 則一棟，之後每 500 則一棟：
  住宅、商店、農場、磨坊、教堂、市政廳，之後是高樓和公園。每進入新階段，隨機挑現有的一半升一級，
  所以新舊風格並存。所有建築換階段時都留在原位。
- **session 的建築**一定升級成新階段的風格，而且畫得比其他建築大：大都會裡是路邊攤、小店、公寓、
  辦公樓和摩天樓，屋頂是青綠或紅色，一眼就能認出來。從村莊起，session 的房子或高塔可能改成
  一種行業，每個 session 固定：房子可能是商店、鐵匠鋪、酒館、鋸木廠或倉庫，高塔可能是教堂、
  市政廳或風車（大都會裡是咖啡廳、商場或其他高樓）。每棟後面還有一兩棟小建築，例如農田、
  攤販或倉庫，組成一個建築群。
- **地圖**在所有視窗都一樣大，有透視：從低處看（離地約 26 度），遠的一邊（上方）寬度大約只有近處的三分之一，遠處的地面
  比較朦朧，每棟建築和每棵樹都有照自己輪廓投下的影子。縮到最小時，營地從最高的屋頂往下填滿視窗的高度，只留一小條天空（左右最多有營地寬度的四分之一在畫面外）；
  滾輪以游標為中心縮放，拖曳可以移動地圖；名字維持同樣大小，會重疊的要放大才顯示。地圖兩側
  外面是丘陵和樹林。
- **旁邊的小人**：session 忙的時候在工作，等你回應時揮手，閒置或休眠時坐在門口，不時在門前走走。
  （v4.18.0 的沿街散步暫時關掉：有它時 WebKitGTK 的網頁程序會當掉，CPU 也高很多。）
- **休眠的 session**：建築留著，晚上不亮燈（城市的窗戶也是暗的），名牌上用淡紫色寫 *hibernating*。
- **動物**：部落裡有鹿、公鹿、狐狸和狼；從村莊起，牛和馬（還有驢和羊駝）養在有籬笆的牧場裡，
  外面也有一些野生動物；城市的馬場在城牆外，街上有狗；大都會裡有狗、一隻鹿和一隻狐狸。牠們會
  吃草、走動、站著，晚上（20:00 到 5:30）不動。小人和動物也有影子。
- **Cross-check 討論**是一堆營火，參與的模型坐在周圍的木頭上；正在回答的站著，步驟進行
  中時有火焰。
- **河**：從村莊起，離廣場最近的河岸有木棧橋碼頭，綁著一艘划艇，小鎮起再停一艘帆船；划艇在河上
  慢慢來回划（大都會是漁船和小帆船，碼頭停的是快艇和拖船）。
- **海灣**：左下角是一片海灣，岸邊有沙灘。從村莊起沿岸有碼頭，比水面高一截：村莊是立在木樁
  上的木碼頭，2 座棧橋、漁船和貨物；小鎮起是石砌碼頭，3 座棧橋、一艘停泊的帆船，水上的石台
  上有倉庫（Medieval City 是 4 座棧橋、兩艘船）；大都會是水泥碼頭，有郵輪、貨櫃船、拖船、
  快艇和貨櫃。
- **滑鼠**：移到上面顯示名稱、狀態和訊息數；雙擊切到它的分頁（結束的會重新啟動，討論會
  打開）；右鍵是 session 清單的選單。按右上角的 ✥ *Rearrange* 後可以移動 session 的建築：
  拖曳時綠圈表示可以放，紅圈表示不行（河上、地圖外、別的 session 的建築上）；其他建築留在原位，
  位置存在這台電腦。按 ✓ *Done* 結束；↺ *Reset all* 全部放回原位，在某一棟上按右鍵 → *Reset place*
  只放回那一棟。
- **上方**：公告板列出未完成的任務（點日期或狀態可以改，和 Tasks 欄一樣；*History* 列出已完成
  和已捨棄的任務，點狀態可以還原），*⚡ Stamina* 顯示各工具剩下的用量，下面是給 Task Reminder 的輸入框。
- **日夜**：依這台電腦的時鐘，8:00 到 16:30 是白天，接著是黃昏，19:30 到 5:00 是夜晚，有人的建築和
  路燈（城市以後才有）會亮，再來是清晨。名字和狀態標記維持白天的亮度。
- **天氣**：依時鐘決定，每個視窗都一樣：晴、多雲（滿天的雲）、雨、霧，11 月到 2 月還會下雪
  （地上會積雪）。每種天氣持續 10 到 20 分鐘，下一種一定不同，換的時候花 3 分鐘慢慢淡入。雨和雪
  落在世界裡，遠處的比較小；下雨時動物會停下來站著。左上角會顯示現在的天氣。
- **季節**：依這台電腦的日期：春天有些樹開花、野花變多；秋天大部分的樹變橘、紅、黃，草地偏金黃；
  冬天樹上積雪，圓形的樹葉子掉光。左上角會顯示現在的季節。
- **煙火**：營地升到新的時期時放大約 10 秒，上方顯示升級的消息（例如「Town → City」）。每台電腦
  每個時期只放一次；第一次打開 Relax mode 時不放。
- 只重畫有變的部分，視窗隱藏或在 Office 模式時完全不跑。完整視窗在小鎮階段（`v4.0.1` 時量的）約占一個 CPU 核心的 9%，
  和當時的 Office 模式一樣；最大時代只在沒有終端機的測試頁量過，約 5%。
- Windows 上如果 WebView2 把視窗裡的地圖畫面清空（曾在別的視窗蓋住之後發生：一片純綠，只剩小人
  周圍幾塊地圖），2 秒內會整張重畫。
- 圖片來自 Kenney 的 *Survival Kit*、*Fantasy Town Kit*、*City Kit (Commercial)*、*Car Kit*、*Watercraft Kit*
  （CC0，[kenney.nl](https://www.kenney.nl)）和 Quaternius 的 *Medieval Village MegaKit*、*Ultimate Animated Animal Pack*
  （CC0，[quaternius.com](https://quaternius.com)），部分重新上色或拉長，由
  `Session HUD/tools/relax_art.py` 產生一次（城市亮著的窗戶再由 `relax_lit.py` 從這些圖片產生）。

## 任務清單

`Task Manager\CLAUDE.md` 告訴 Claude session 如何維護任務清單：`tasks.md` 的格式、
任務如何排序，以及何時同步 Excel。在工作資料夾裡開的任何 session 直接說
（「加個任務：…」、「…做完了」），它就會編輯 `tasks.md`；Agent Mission Control
會在 30 秒內反映變更。

## 在視窗裡操作

- **分頁**：右欄每個執行中的 `agents.json` session 一個分頁。勾了 *Open on start*
  （session 清單的右鍵選單）的會隨視窗啟動；`+` → *History* 可啟動清單裡其他的 session（旁邊的
  `✕` 會先確認，再把已關閉的 session 從 `agents.json` 刪掉，對話仍留在原工具的紀錄裡），`×` 結束
  一個。新增 session 或 fork 時名稱已存在，會先確認，再在原位置取代舊的。在分頁裡打字就跟一般終端機一樣。關掉視窗會結束所有分頁；對話會保留，下次接著
  繼續。已經在別的終端機執行的 session 會留在原處，不會有分頁。
- **休眠**：分頁的 session 閒置 30 分鐘（沒有在跑、沒有在等你回答、沒有打字），就會結束它的程式來
  釋放記憶體，每個約 150 MB。它的分頁和窗格會藏起來，Session Monitor 顯示 *hibernating*。
  在 Session Monitor 裡雙擊它那一列（手機頁在 *Hibernating* 底下選它）就會重新啟動、接回同一段
  對話，放進目前選中的窗格；從輸入框傳文字給它也會先叫醒它。休眠期間其他 session 的 SendMessage
  送不到它（程式已結束，清單裡看不到），但可以透過 AMC 傳：AMC 會叫醒它，再把訊息打進去，開頭是
  `[message from <寄件分頁> via amc_send]`：
  `python3 "Session HUD/amc_send.py" "<分頁名稱>" "<訊息>"`（會印出 `sent` 或失敗原因）。要讓 Claude
  session 自己會用，在 `~/.claude/rules/` 加一條規則，例如「ListAgents 找不到對方時，用 amc_send.py
  傳」，並寫上完整路徑。原本在等你回答的問題或它跑的 `/loop` 也會消失。以下不會休眠：
  - 背景還有指令在跑的 session（它底下有在分頁開啟一分鐘以後才啟動的程式），例如 Claude 丟到背景跑的長時間 build；
  - 右鍵選單勾了 *Keep awake* 的 session（存成 `agents.json` 的 `"keepAwake"`）：在跑 `/loop` 或提醒的 session 請勾這個；
  - 還沒找到對話的新 Codex 或 Antigravity 分頁。
  視窗以外的排程（Daily Summary 的工作排程器、雲端的 `/schedule`）不受影響。要讓閒置的 session 馬上
  休眠，在 Session Monitor 它那一列按右鍵 → *Hibernate*；選了好幾列時，能休眠的會一起休眠。在跑、在等你
  回答、勾了 *Keep awake*、或還有它啟動的指令在跑的 session 會跳過，原因寫在 Session Monitor 下方。
  對在跑或在等你回答的 session 按 *Terminate*，選單會先問一次：再按一次才會結束它。
- **透過藍牙傳訊息到另一台電腦的 AMC**：兩台各跑一個 AMC 時，一台的 session 可以傳訊息到另一台的分頁：
  `python3 "Session HUD/peer_send.py" "<另一台的分頁名稱>" "<訊息>"`（會印出 `sent` 或失敗原因；舊名 `bt_send.py` 也還能用）。
  訊息會經過這台的 AMC、藍牙 RFCOMM 頻道 7，到另一台的 AMC，由它打進那個分頁（休眠中會先叫醒），
  開頭寫著寄件的分頁、電腦和回覆用的完整指令，所以對方照著跑就能回覆。設定：兩台先在系統裡配對，再在各自的
  `⚙` → *Remote Access* → *Bluetooth backup* 填對方的藍牙位址和兩個頻道，按 *Save*，然後重開 AMC。連過的每一台都會留在清單裡（`"btPeers"`），名稱用系統配對時的名字：
  按 *Use* 換成那台（重開 AMC 才會改聽它），按 *Forget* 從清單刪掉；刪掉正在用的那台就等於關掉藍牙備援，
  之後只走 Tailscale（重開 AMC 才會停止監聽）。設定（存在
  `Session HUD/hud-config.json` 的 `"bluetooth": {"peer": "<對方的藍牙位址>", "channel": 11, "peerChannel": 8}`）。`"channel"` 是這台等連線的頻道，`"peerChannel"` 是對方等連線的頻道，所以兩台交叉設定：一台 11
  和 8，另一台 8 和 11（Linux 和 Windows 之間實測可用的組合）。不要用頻道 7：Windows 連到 Linux 的 7 會出現
  WinError 10048，原因還不知道。Tasks 上方會畫出兩台電腦（左邊是這台），對方名稱後面的圖示是最近一則訊息走的路
  （點陣是 Tailscale、ᛒ 是藍牙；還沒有訊息時，標的是會先試的那條）：中間的線在最近一則訊息成功時是綠色、
  失敗時是紅色、還沒有訊息時是黃色，這台沒在監聽時是灰色點線；這台在送時有一條一明一暗的虛線箭頭往右流，在收時
  往左流。有群組時，每一台其他電腦各一行，名稱後面寫它所在的群組；走哪條路的圖示放在名稱前面。滑鼠停在某一行上
  會顯示它的頻道和最近的訊息。這些行預設收成一行（`▸ ⇄ 4 computers: 2 ok, 1 failed, 1 new`，⇄ 的顏色取最差的那台），
  點一下展開或收起。雙擊某一行，會在瀏覽器打開那台的遠端桌面（port 8771）：*Direct link* 存過它的 token 就直接帶上，
  沒有的話網頁會要你貼上。只接受那個位址連進來；收到的文字會打進那個 session，
  所以不要在有陌生人靠近的地方開著。
- **透過 Tailscale 傳訊息到另一台電腦的 AMC**：同一個 `peer_send.py`，在 `⚙` → *Remote Access* 的
  Tailscale 那段設定好之後會先走 Tailscale，連不上對方的 AMC 時才改走藍牙（下面的 *Bluetooth backup* 那段）。
  設定方式（兩台各做一次）：打開 remote access，按 *Copy this computer's token*，到另一台的 *Its token* 貼上，
  並填這台的 Tailscale 位址，按 *Save*。連過一次的電腦都會記住，名稱用它在 Tailscale 上的裝置名稱，之後換回那台
  不用再填位址和 token：按 *Use* 就改送到那台，按 *Forget* 會把它的 token 從這台刪掉。存在 `hud-config.json` 的
  `"peers"`，正在用的那台是 `"peer"`（不會 commit）。拿到 token 就能完全控制那台
  AMC：某一台按了 *New token*，要把新的貼到另一台。訊息開頭會寫 `via peer_send (Tailscale)` 或 `(Bluetooth)`，
  Tasks 上方的連線圖兩種都會顯示。只設 Tailscale 也會顯示；這台的 remote access 關著時是灰色（對方的訊息進不來）。
- **⚙ → Remote Access** 先顯示總覽：Tailscale 的步驟，再來每個部分一行，並寫著它現在的內容（*Phone and remote desktop links*、
  *Groups*、*Direct link*、*Bluetooth backup*）；每個部分各自一頁，用 *◂ Remote Access* 回總覽。選單比視窗高時，會在選單裡捲動。
- **電腦群組**：在 `⚙` → *Remote Access* → *Groups* 按 *Create group*（這台會是第一個成員），再按 *Add computer*，
  會列出同一個 Tailscale 網路上有開 AMC、還不在群組裡的電腦；按 *Invite*，對方的 AMC 視窗上方會問要 *Allow* 還是
  *Deny*。對方按 Allow 後，每個成員都會有它，不用複製 token。之後任何成員的 session 都可以傳訊息到另一台的分頁：
  `python3 "Session HUD/peer_send.py" "<電腦名稱>/<分頁名稱>" "<訊息>"`，訊息裡也會寫用同樣格式回覆。只有成員能傳：
  訊息要帶群組的密鑰，而且要從成員的 Tailscale 位址送出。*Remove* 移除一個成員（之後它的訊息都會被拒絕），*Leave*
  讓這台退出。每次變更都會送到所有成員，每台 AMC 在啟動時和每 10 分鐘也會向其他成員要最新的名單，所以當時關機的
  電腦也會跟上。存在 `hud-config.json` 的 `"groups"`（不會 commit）。只走 Tailscale；每台都要是這一版的 AMC。
- **Session 清單**：雙擊 session 會切到它的分頁（沒有終端機的 session，例如排程跑的
  `claude -p`，會顯示它是背景工作）。右鍵有 Copy、Copy all rows、
  Open on start、Terminate、Fork、Model；在分頁列的分頁上按右鍵，也會跳出同一個選單。上下拖曳 session 可以調整順序，順序存進 `agents.json`，
  分頁列也會跟著變。Ctrl+點可以加選或取消一個 session，Shift+點可以選一段範圍；在選到的其中一個上按右鍵，
  *Copy* 和 *Terminate* 會一次套用到全部（其他項目只能用在單一 session）。
- **選取和釘選文字**：在分頁裡拖曳選取（雙擊選一個字）。Claude 和 Codex 會接管滑鼠，
  在它們的分頁裡左鍵改成選取，不會傳給它們；滾輪照常讓它們捲動。在選取的文字上按右鍵
  有 *📌 Pin* 和 *Copy*。有釘選的窗格上方多一行（`📌 2 · <最新一則>`），點它展開清單，
  `×` 取消釘選。每個 session 各自一份，存在 `agents.json` 旁邊的 `pins.json`，和遠端桌面、
  手機頁共用。
- **Model**：右鍵選單的 *Model* 選 session 要用的模型：*Claude default*（不加
  `--model`，由 Claude Code 依方案和版本決定）、`fable`、`opus`、`sonnet`、`haiku`。
  選擇會存成 `agents.json` 裡的 `"model"`，啟動時以 `--model` 傳入。idle 的分頁會立刻
  重開並接續同一段對話；busy 或 waiting 的不會被中斷，下次啟動才套用。不在
  `agents.json` 裡的 session 沒有 Model 可選。Codex session 列出的是 *Codex default*
  和 Codex 自己選單裡的模型（來自 `~/.codex/models_cache.json`），以 `-m` 傳入。
  Antigravity session 列出的是 *Antigravity default* 和 `agy models` 列出的模型，以
  `--model` 傳入。
- **Fork**：在 Claude session 上按右鍵 → *Fork…*，或 `+` → *Fork session…* 貼上任一個
  Claude session id（不在 `agents.json` 裡、或在別的資料夾開的也可以），再輸入名稱。會在
  `agents.json` 新增一筆：這個名稱、新的 id、來源的 model、`"fork_of": "<來源 id>"`，並在分頁
  啟動 `claude --resume <來源 id> --fork-session --session-id <新 id>`：帶著到目前為止的對話，
  用自己的 id 繼續，來源 session 保持不變。之後再啟動就和其他 session 一樣接續 fork 這段對話。
  Codex session 也能用同樣的方式 fork，用的是 `codex fork <它的 thread>`（`"tool": "codex"`、
  `"fork_of": "<thread>"`），新的 thread 會像新開的 Codex 分頁一樣自動找到。Antigravity session 不能 fork。
- **安裝工具**：`+` 選單裡沒裝的工具會顯示成 *New … session… (install)*。點它會出現
  *Download and install it*，會開一個 `Install …` 分頁，執行該工具官方的安裝程式，裝在使用者
  資料夾、不需系統管理員（Linux：`curl -fsSL https://claude.ai/install.sh | bash`、
  `https://chatgpt.com/codex/install.sh | sh`、`https://antigravity.google/cli/install.sh | bash`；
  Windows 用對應的 `install.ps1` 以 `irm … | iex` 執行）。安裝程式問問題就在分頁裡回答，按 Enter
  關閉。之後會重新讀 PATH，不用重開就能 `+` → *New … session…*。第一次啟動時要登入。
  啟動失敗時選單會顯示原因；分頁的輸出也會寫進 `Session HUD/amc-web.log`（Windows）。
- **Codex 分頁**：`+` → *New Codex session…* 會新增一筆 `"tool": "codex"` 的 session，
  並在分頁裡啟動 `codex`（有 `prompts/<name>.md` 時會當成第一則訊息送出）。Codex 的
  session id 由它自己決定，而且要送出第一則訊息才會寫出對話紀錄
  （`~/.codex/sessions/<年>/<月>/<日>/rollout-…-<id>.jsonl`），所以送出第一則訊息後，
  id 才會存進 `agents.json` 的 `"thread"`；之後這個分頁就以 `codex resume <thread>`
  啟動。在那之前 session 清單的 id 欄顯示 `new`；還沒送出訊息就關掉的分頁，下次會開
  新的對話。清單只會列出這個視窗裡的 Codex 分頁（Codex 沒有執行中 session 的登錄檔），
  狀態也只有 busy 和 idle：等你核准指令的 Codex session 會顯示 busy。用量面板的 CODEX
  那一行和圓餅圖，是 Codex 在這台電腦上最近一輪對話後記下的帳號額度，方案有幾個額度
  視窗就有幾個圓餅（免費方案只有一個，30 天），所以在別處的用量要等這裡下一輪對話後
  才會顯示。
- **Antigravity 分頁**：`+` → *New Agy session…* 會新增一筆 `"tool": "agy"` 的
  session，並在分頁裡啟動 `agy`（有 `prompts/<name>.md` 時用 `-i` 當成第一則訊息）。跟
  Codex 一樣，agy 要送出第一則訊息才會建立對話
  （`~/.gemini/antigravity-cli/conversations/<id>.db`），之後 id 存進 `"conversation"`，
  分頁就以 `agy --conversation <id>` 啟動。第一次在工作資料夾啟動時 agy 會問要不要信任
  這個資料夾，在分頁裡回答即可。busy／idle 看對話的最後一步；按 Esc 中斷的那一輪，大約
  一分鐘後才會變回 idle。
- **Cross-check**：`+` → *Cross-check…* 讓 Claude、Codex、Antigravity 一起回答同一個問題
  （各自選模型；有安裝的工具都預設勾選，模型預設 Sonnet、Codex 自己的預設、agy 的 medium Flash）。*discuss*：大家先各自回答，之後每一輪
  看到別人的答案再修正，最後由 lead 整理。*review*：lead 回答，其他人審查，lead 回覆修正，
  最後由第一位審查者整理。輪數 1–3（預設 2），字數上限有兩個：每則回覆（預設 200），以及整理和每次的結論（預設 500）；0 = 不限。
  會開成一個 `⚖` 分頁：每一輪並排顯示，最下面可以追問（你問的內容會顯示在回答上方；每個參加者回答後，再由一位寫結論）。
  參加者以 print 模式執行（`claude -p`、`codex exec`、`agy -p`），各有自己的對話，每一輪接續；
  能讀工作資料夾裡的檔案但不會修改，每一輪都會用到該工具的額度。整理或結論卡片上的
  *Send to…* 會把它打進某個 session 分頁，讓那個 session 去執行。session 清單裡討論以 `⚖`
  顯示，tokens 是所有模型的總和；右鍵有 Open on start、Terminate（停掉正在跑的步驟並關閉
  分頁）、Settings…（名稱、模型、lead、字數上限）。存在 `Session HUD/discussions/`（不進
  git），可以從 `+` → *History* 再打開；旁邊的 `✕` 會先確認，再永久刪除（進行中的不能刪）。
  Codex 參加討論還沒實測過。
- **用量**：每個工具一段。CLAUDE：5 小時區段、今天和本週用量、本週何時重置（用帳號的
  時間，讀不到時用 `weekResetWeekday`／`weekResetHour`）、用了哪些模型。CODEX：每個額度
  視窗和重置時間。ANTIGRAVITY（`agents.json` 有 agy session 時）：每組模型的週額度，每
  10 分鐘在背景開一個看不到的 `agy` 打 `/usage` 讀出來（約 5 秒，不會用到模型額度，也不
  會新增對話）。0% 的限制不顯示；全部限制都是 0% 的工具整段不顯示。
- **精簡顯示**：*Session Monitor* 右邊的 ⓘ 會把用量改成每個工具一行，每個限制是一條短長條加百分比；
  *Session* 旁邊的 ⓘ 會讓 Session 清單只顯示名稱、活動曲線和狀態，每個一行。開啟時按鈕會亮，和 Tasks 的時鐘一樣，
  選擇會記住。兩個都開時，Session Monitor 會移到任務清單下面，它自己那欄消失，空間讓給終端機；這時 Tasks 欄至少 300 px 寬。
- **欄寬**：拖動三欄之間的分隔線可以調整寬度，寬度會記住。`⚙` → *Show*（只用於 Office）可以分別隱藏或顯示
  *Tasks*、*Connection*（Tasks 上方的連線圖）、*Session Monitor* 和 *Sessions*（終端機），切換時選單不會關掉。剩下的欄會補滿空出來的位置
  （Tasks 和 Connection 都關掉時整個 Tasks 欄消失；關掉 Sessions 時右邊留一條窄邊放 `⚙`），至少會留一欄，選擇會記住。
- **按鍵**：Ctrl+Tab／Ctrl+Shift+Tab 切到下一個／上一個分頁；滑鼠滾輪在分頁列上可以左右捲動。
  **滑鼠手勢**（跟 Vivaldi 一樣）：按住右鍵再滾滾輪，往下是下一個分頁、往上是上一個，視窗裡哪裡都可以。
  右鍵選單因此改成放開右鍵時才出現；有滾滾輪就不出現。
- **字體大小**：`⚙` → *Font size* 的 −／+（9 到 24），或 Ctrl+Shift+=／Ctrl+Shift+-，Ctrl+Shift+0 恢復成 14，
  可以調整終端機的字體大小，會記住。
- **高度**：拖動用量下面的分隔條，可以調整用量和 Session 清單各佔多少；Session Monitor 停靠在任務下面時，
  它上方的分隔條可以調整它的高度。雙擊分隔條恢復原本的高度，高度會記住。
- **檔案**：從檔案管理員把檔案拖到某一格，會把完整路徑打進那個分頁。
- **圖片**：剪貼簿裡是圖片時按 Ctrl+V（或 Ctrl+Shift+V），會存成暫存資料夾裡的
  `amc-paste/paste-<時間>.png`（Linux 是 `/tmp`），並把路徑打進分頁；送出後 Claude 會讀那張圖。
  文字照常貼上。Ctrl+V 現在是貼上，不再原樣送給程式。截圖工具只複製檔案連結時，會貼上那個
  檔案的路徑。Linux 上 GTK 讀不到圖片時會改問 `wl-paste` 或 `xclip`，還是沒有圖片就把剪貼簿
  提供的格式寫進 `Session HUD/amc-web.log`。
- **分頁狀態**：每個分頁前的圓點是 session 狀態的顏色（busy 藍、idle 綠），busy 時圓點會閃。不在畫面上的
  分頁，session 跑完或在等你時會閃爍。
- **窗格（跟 VS Code 一樣）**：把分頁從分頁列拖到終端機區域。放在某個窗格的左、右、
  上、下邊緣，會在那一側切出新窗格；放在窗格中間，則取代那格原本的分頁。窗格可以自由
  巢狀（左右、上下或混合），窗格之間的分隔線可以拖動調整大小。點分頁會放進目前選中的
  窗格，如果它已經顯示在某格，就改選那一格；點一下窗格即可選中。窗格右上角的 `⊟` 會
  關閉窗格（session 繼續執行，分頁也還在分頁列上）；session 結束的窗格會自動關閉。
  版面會保留到下次啟動，屆時沒在執行的 session 會被拿掉。
- **分頁順序**：在分頁列上左右拖曳分頁，會有一條亮綠線標出放下的位置。順序會存進
  `agents.json`，下次啟動仍然保留，session 清單也會照這個順序排。
- **全寬**：分頁列右邊的 `⇔` 會收起任務欄和 Session Monitor，讓窗格佔滿整個視窗；
  再按一次 `⇔` 回到三欄。
- **主題**：分頁列右邊的 `⚙` → *Theme ▸* 列出主題：Classic（原本的黑底綠字，預設）、Dark、Light、
  Monokai、Solarized Dark、Solarized Light、Dracula、Nord、Gruvbox Dark、One Dark。
  主題會套用到整個視窗和終端機，下次啟動仍然保留。*Theme ▸* → *Edit colours…* 會打開調色盤，
  做你自己的主題 *Custom*：先選一個主題當起點，再點 19 個顏色中的任一個（視窗 15 個，例如
  Background、Accent、Busy、Waiting；終端機 4 個：背景、文字、游標、選取），用系統的取色器改。
  改的同時視窗就會跟著變。之後 Custom 會和其他主題列在一起，存在這台電腦上。
  *Theme ▸* → *Background image…* 可以在視窗上疊一張你自己的半透明圖片：選圖、鋪法（Fill、Fit、
  Stretch、Centre、Tile）、大小（Centre 和 Tile 才能調）和透明度。滑鼠點擊會穿過它。圖存成
  `Session HUD/web/user-background.<副檔名>`，所以遠端桌面那頁也看得到；Relax 模式下不顯示。*Source* →
  *Slide show of a folder* 會依檔名順序輪流顯示一個資料夾裡的圖：打路徑後按 Enter 或按 *Browse…*，*Every*
  設 1 到 60 分鐘（預設 5），*Next ▶* 馬上換下一張。勾 *Shuffle* 會隨機播放，每輪每張各一次，每輪重新
  洗牌（三張以上才有作用）。顯示中的那張會複製到 `Session HUD/web/user-background-slides/`；在 Relax
  模式，或瀏覽器引擎回報頁面隱藏時，暫停換圖。
- **預設 AI**：`⚙` → *Default AI ▸* 選 Claude、Codex 或 Antigravity（只能選有裝的），
  `Task Reminder` 和 `Session Manager` 第一次送出訊息建立時就用它。存在
  `Session HUD/hud-config.json` 的 `"defaultTool"`。這兩個分頁已經用別的工具時會先問：
  *Move them to …* 會在原位置換成新的一筆（新 id、新工具、不帶 model），原本開著就重開；最近
  50 則對話寫進 `Agents Launcher/handoff/<名稱>.md`（不進 git），新分頁會先讀它。舊對話留在
  原工具裡；Antigravity 的讀不到，所以從頭開始。*Only for new ones* 則不動它們。沒選時依序用
  Claude Code、Codex、Antigravity。
- **帳號**：`⚙` → *Accounts ▸* 顯示每個已安裝工具登入的帳號（`claude auth status`、
  `codex login status`）。*Switch…* 會開一個 `Claude login`／`Codex login` 分頁，執行工具自己的
  登出和登入（瀏覽器會開登入頁），按 Enter 後關閉。之後這個工具的所有分頁都改用新帳號。
  *Agy · Switch…* 會開一個 `Agy login` 分頁執行 `agy` 並自動打 `/logout`；接著在裡面打
  `/login` 登入，再退出 agy（Ctrl+C）關閉分頁（agy 無法顯示目前登入的帳號）。
- **更新**：`⚙` → *Update* 會先確認，再把這個資料夾更新到 GitHub `master` 上最新的版本 tag，並顯示結果。
  tag 之後的 commit 可能還有 bug，所以不會拿；已經超過這個 tag 的就留在原地。
  有新版本時，Agent Mission Control 會透過啟動程式自己重開（所有分頁跟著重開，對話會接續）；
  重開後會跳出一次視窗，列出這次更新的內容（`CHANGELOG.md` 的標題）。已是最新版或出錯時不會重開。不是 git clone 的資料夾
  （下載的 zip、複製來的）會先變成停在這個 tag 的 clone：你自己的檔案（`agents.json`、`hud-config.json`、
  `tasks.md`…）不動，跟 GitHub 不同的程式檔會先備份到 `.update-backup/<時間>/` 再換掉。已經是 clone 時，新版本會覆蓋到的、在這台改過的檔案（或沒被追蹤的同名檔案）也一樣先搬到那裡，訊息會寫出是哪些檔案。沒有 git 時會先幫你裝：Windows 下載最新的 MinGit（Git for Windows
  官方的 zip，不需系統管理員）到 `%LOCALAPPDATA%\Programs\MinGit`，只給 Agent Mission Control
  用；Linux 會跳出系統密碼視窗執行 `apt-get install git`。
- **開發者模式**：`⚙` → *Developer mode* 要先同意警告才會開啟，只影響這台電腦（存在 `hud-config.json`）。
  開啟後 *Update* 會列出 GitHub `master` 最近 30 個 commit（標出 tag，目前所在的有 `●`），確認後更新到你選的那個，
  新的舊的都可以。這份有還沒推上 GitHub 的 commit、不在 `master` 分支，或會蓋掉還沒 commit 的修改時會拒絕。
  再點一次就關閉，*Update* 恢復只跟版本 tag。
- **重新啟動**：`⚙` → *Restart*（會先確認）會關掉視窗再開新的；分頁會結束，再接續原本的對話。
- **意見回饋**：`⚙` → *Send feedback…* 會用預設瀏覽器開 GitHub 的新 issue 頁面（github.com/Qertile/Agent-Mission-Control/issues/new），並先替不知道怎麼寫的人填好：標題、三個簡單的問題、這次執行的錯誤（完整的 traceback、啟動失敗的分頁、15 秒內就結束的分頁和工具最後說的話、畫面上跳出的訊息）、之前執行的錯誤，以及版本、系統、工具和設定。遠端 token、session 名稱、分頁裡打的內容和家目錄名稱都不會放進去。要在 GitHub 上按送出才會送出；issue 是公開的，送出前請先看過。

- **到期日**：點任務的日期（或 `no due`）會跳出小月曆（每週從週日開始），選好的日子寫進 `tasks.md`
  並同步到 Excel。
- **狀態**：點任務的狀態（或 `-`）選 Pending／Ongoing／Checking／Finished／Discard。
  選 Finished 會先問結果（按 Enter；空白 = `finished`；Esc 取消），在任務底下寫
  `→ 結果 (日期)：…`（有子項目時，寫在每個還沒有結果的子項目底下），再把任務打勾，立刻從
  清單消失。Discard 也會用同樣的方式問原因（空白 = `discarded`），寫成 `discarded: <原因>`，
  再把任務從 `tasks.md` 拿掉，Excel 裡那幾列改成 Discarded。
- **任務歷史**：任務清單右上角的時鐘會列出已完成的任務（最新的在上面，附結果）和
  Discarded 的任務；點任務的 Finished／Discarded 選 *Restore → Pending* 可以還原。還原已完成
  的任務時，會刪掉完成當天加上的結果行；還原 Discarded 的任務時，會拿掉丟棄的原因。
- **聊天框**：任務清單下方的輸入框會把你打的內容送進 `Task Reminder` 分頁並送出
  （Shift+Enter 換行）。還沒有 `Task Reminder` 時，第一次送出會把它加進 `agents.json`
  並開出分頁，用的是 `⚙` → *Default AI* 選的工具（`Session Manager`
  也一樣，但它用的 ListAgents 和 SendMessage 只有 Claude Code 有）。

## 每日總結

| 排程 | 時間 | 功能 |
|---|---|---|
| Claude Daily Review | 平日 09:30 | 開一個終端機視窗，針對最新報告中仍未結案的項目，一次一項詢問你。 |
| Claude Daily Summary | 平日 19:00 | 讀取當天工作資料夾內的 Claude session，寫成 `Daily Summary\Reports\<日期>.md`。 |
| Claude Weekly Summary | 每週五 19:30 | 把當週的每日報告彙整成一份週報。 |

一次註冊三個排程：
```
powershell -ExecutionPolicy Bypass -File "Agent-Mission-Control\Daily Summary\setup-schedule.ps1"
```

這些排程都在無人值守下執行。若要讓它們用自己的 Claude 登入，把 OAuth token 放在
`Daily Summary\oauth-token.txt`（只有一行，不含其他內容）；沒有這個檔案時，會使用
該裝置原本的 Claude 登入。這個檔案請自行保管：不要複製到其他裝置，也不要 commit
（`.gitignore` 已經排除它）。

可選的筆記來源：每日總結也會讀取 `<工作資料夾>\Obsidian Vault\MyNotes\<日期>.md`，
前提是該檔案存在且含有 `#work` 標籤。

## 授權

MIT，見 [`LICENSE`](LICENSE)。可以自由使用、複製、修改和分享 Agent Mission Control，商業用途也可以，
只要保留版權聲明。有兩個部分維持各自的授權：xterm.js（`Session HUD/web/vendor/LICENSE-xterm.txt`，MIT），
以及用 Kenney 和 Quaternius 素材做的 Relax mode 圖片（`Session HUD/web/relax/LICENSE.txt`，CC0）。
