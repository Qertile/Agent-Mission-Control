# Changelog

All notable changes to this project are listed here, newest first.

## Versions

| Tag | What it is |
|---|---|
| `v5.8.2` (current) | `v5.8.1` plus the README reordered (what it is and how to install first; this version table moved here), a Security section, and `tests/` with tests to rerun. No change to AMC itself. See below. |
| `v5.8.1` | `v5.8.0` plus a fix: ⚙ → *Update* no longer stops at "Aborting" when a file here is in the new version's way; it is moved to `.update-backup/` (issue #7). See `CHANGELOG.md`. |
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

## 版本（繁體中文）

| Tag | 內容 |
|---|---|
| `v5.8.2`（目前） | `v5.8.1` 再加上 README 重排（先講用途和安裝，版本表移到這裡）、安全須知，以及可以重跑的 `tests/`。AMC 本身沒有改。詳見下方。 |
| `v5.8.1` | `v5.8.0` 再加上修正：⚙ → *Update* 遇到這台有檔案擋到新版本時，不會再只停在「Aborting」，那些檔案會搬到 `.update-backup/`（issue #7）。詳見 `CHANGELOG.md`。 |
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

## Changes

## 2026-12-26 – v5.8.2: README reordered, a Security section, and tests

### Changed
- README: what AMC is, its folders, Requirements and Setup now come first (Requirements was
  at line 121, after the version table; it is at line 16). The version table, English and
  Chinese, moved to the top of this file; the README names the current version and points
  here. "Your own files" sits after Setup.

### Added
- README → Security (and 安全須知): remote access is off until turned on and listens only on
  the Tailscale address; the token is full control and what to do when it leaks; where
  other computers' tokens are kept; groups give messages, not control; Bluetooth takes only
  the paired address; the usage figures come from a non-public endpoint and AMC keeps the
  last reading when it fails.
- `tests/` (Python's own unittest, no AMC window, none of your files): linked computers
  (Direct link, Bluetooth backup, the remote desktop link), groups (three AMCs on
  127.0.0.2-4 over real HTTP: invite, deny, accept, a message across, a wrong code, a removed
  member's old key refused, leaving) and ⚙ → Update with a changed and an untracked file in
  its way. Run `python3 -m unittest discover -s tests -v`; 8 tests pass.

## 2026-12-26 – v5.8.1: Update no longer stops at "Aborting" (issue #7)

### Fixed
- ⚙ → Update stopped with only "Aborting" when a file of the copy was changed there, or one
  not tracked had a name the new version brings: git refuses to overwrite them, and AMC showed
  only git's last line. Those files are now moved to `.update-backup/<time>/` (as on the first
  Update of a folder that is not a clone) and the update goes on, its message naming them; a
  failure shows git's own reason. Git's messages are read in English whatever the system's
  language, so the files can be found on a Chinese Windows too. Checked on a test clone with
  one changed and one untracked file in the way: both backed up, the update done.

## 2026-12-26 – v5.8.0: ⚙ → Show for each part of the page

### Added
- ⚙ → Show: *Tasks*, *Connection* (the link above Tasks) and *Sessions* (the panes) can be
  hidden, as *Session Monitor* could; the columns left take the room. The Tasks column goes
  when Tasks and Connection are both off (and the Session Monitor is not docked in it); with
  Sessions off, the last column is a narrow strip with ⚙ alone, so everything can be shown
  again. A switch that would leave no column does nothing. Kept as `amc-show`.

### Changed
- The menu stays open while Show's switches are clicked, its tick turned at once; in Relax
  the greyed switches do nothing (they did switch before).

## 2026-12-26 – v5.7.0: Remote Access in pages; the link above Tasks folded, double-click for remote desktop

### Added
- The link above Tasks: double-click a computer's row for its remote desktop page (port 8771)
  in the browser, with its token when ⚙ → Remote Access → Direct link keeps one; without, the
  page asks for it (a group gives messages only, not its members' tokens).

### Changed
- The link above Tasks is folded into one line by default: how many computers and how their
  latest messages went (`▸ ⇄ 4 computers: 2 ok, 1 failed, 1 new`, ⇄ coloured by the worst);
  a click shows or hides a row for each, remembered.
- ⚙ → Remote Access opens on an overview (Tailscale's steps, then a row for each part with what
  it holds now), each part on a page of its own: Phone and remote desktop links, Groups,
  Direct link, Bluetooth backup.

### Fixed
- A menu taller than the window was pushed up past its top, which could not be scrolled to
  (Remote Access with two groups): menus now scroll inside, their top in the window.

## 2026-12-09 – v5.6.0: groups of computers; the agy window on Windows 11

Brings the groups below (`43a08c0`), and:

### Changed
- The link above Tasks has a row for each other computer: the one in use, then each group
  member, with its group's name; each row has its own colour, arrows and latest messages
  (hover). The Tailscale / Bluetooth icon comes before the name, so a long name cannot hide it.

### Fixed
- Windows 11: the agy window still came up on the screen (issue #6). Windows 11 hands a new
  console to Windows Terminal, which COM starts on the screen, not on AMC's hidden desktop.
  The helper now starts through `conhost.exe`, which keeps the console its own. Checked on a
  Windows 11 PC (build 26300): a console started on the hidden desktop the usual way showed on
  the screen, through `conhost.exe` it did not, and waiting on `conhost.exe` waits for the
  program inside (4.1 s, its result written).

## 2026-12-09 – untagged: groups of computers

### Added
- ⚙ → Remote Access → Groups (`Session HUD/amc_groups.py`): computers whose AMCs may message
  each other over Tailscale. *Create group*, then *Add computer* lists the AMCs on the Tailscale
  network (`/api/hello`); *Invite* asks the one picked, whose AMC shows *Allow* / *Deny* at the
  top of its window; Allow fetches the group from the one that asked, with a one-time code, and
  every member gets the new list. `peer_send.py "<computer>/<tab>"` sends to a member by its
  name; the receiver takes it only with the group's key from a member's Tailscale address, so a
  member removed is refused. Changes go to every member, and each AMC asks the members for the
  group at start and every 10 minutes, keeping the highest version. Checked with three AMCs on
  this computer (127.0.0.2/3/4, real HTTP): invite, deny, allow, a message by computer/tab, a
  wrong invitation code refused, a removed member dropping the group and refused with the old
  key, leave, and catching up by sync.

## 2026-12-09 – v5.5.0: linked computers kept; bt_send.py is now peer_send.py

Brings the untagged change below, since v5.4.1.

## 2026-12-09 – untagged: linked computers kept; bt_send.py is now peer_send.py

### Added
- ⚙ → Remote Access keeps each computer linked, over Tailscale and over Bluetooth, in a list
  (`"peers"` and `"btPeers"` in hud-config.json): a computer is linked once, by its address and
  token (or Bluetooth address and channel), named by its Tailscale device name or its paired
  Bluetooth name; after that *Use* makes it the one in use and *Forget* removes it. The one in
  use stays `"peer"` / `"bluetooth"`, so sending is unchanged, and a computer set before joins
  the list by itself. Switching over Bluetooth still needs AMC's restart, as before; over
  Tailscale it is at once. The Bluetooth *Clear* button gave way to *Forget*.

### Changed
- `bt_send.py` is now `peer_send.py`, as it goes over Tailscale first and Bluetooth only as the
  backup; messages are headed `via peer_send (…)` and say to answer with `peer_send.py`.
  `bt_send.py` stays as its old name, so commands and rules written with it keep working.

## 2026-12-09 – v5.4.1: Windows, no agy window flashing up (issue #6 closed)

Brings the untagged fix below, since v5.4.0: AMC's agy calls on a desktop that is never
shown. Checked on a Windows PC for 60 minutes (23:41 to 00:41) with a watcher looking every
50 ms for a window with "agy" in its title on the screen: none, while AMC called agy 12 times
(6 usage reads, 6 `agy models`), all on the hidden desktop.

## 2026-12-08 – untagged: Windows, AMC's agy calls on a desktop never shown (issue #6)

### Fixed
- Windows: the agy window still flashed up with `e616c05` (seen at 17:57 on a Windows PC
  here, a minute with both calls), so it is something agy itself opens with a console of its
  own, which no flag of AMC's reaches. Both calls, `agy models` and the usage read, now run in
  `Session HUD/agy_call.py`, started on a desktop of its own (`AMC-agy`, CreateDesktop) that
  is never on the screen: whatever they open opens there. The result comes back through a
  temp file; when the desktop cannot be made, AMC calls agy itself as before.
  `amc-web.log` says `agy models on the hidden desktop: started` / `ended` (and the same for
  `agy usage`). Checked on a Windows PC (Python 3.12.10): a console window started the usual
  way showed on the screen, the same one on the hidden desktop did not, and both calls
  returned their results there (1.3 s and 4.1 s) with no agy window on the screen meanwhile.

## 2026-12-08 – v5.4.0: a download button on the remote desktop

Brings the four untagged releases below, since v5.3.0: the remote desktop's download button,
which opens the computer's folders to bring a file, or a folder as a zip, sorted by name or by
time; *Clear* for the Bluetooth backup; and, on Windows, `agy models` in a hidden console, the
likely cause of the agy window flashing up (issue #6, being checked on Windows).

## 2026-12-08 – untagged: the download window sorted by name or by time

### Added
- Remote desktop, download window: a choice right of the path, *Name* or *Modified, newest
  first*, folders first either way; names without case and with numbers in order (file2
  before file10). The choice is kept, and changing it reorders the list without reading the
  folder again. Drawn both ways in WebKitGTK.

## 2026-12-08 – untagged: Windows, `agy models` in a hidden console (issue #6)

### Fixed
- Windows, likely the agy window that flashed up (issue #6, part 1): `agy models`, which AMC
  runs every 10 minutes, ran with no console at all (CREATE_NO_WINDOW), so a console program
  agy starts in turn got a new console of its own, shown and titled with its path. It now runs
  in a console of its own that is hidden, which what it starts shares. The likely cause, from
  the Windows computer here: agy runs only when AMC calls it (no agy task, startup entry or
  process of its own), and the other call, the usage read, runs in a hidden terminal already.
  Not yet seen on Windows; `agy models` still lists the models on Linux.

## 2026-12-08 – untagged: Clear for the Bluetooth backup

### Added
- `⚙` → *Remote Access* → *Bluetooth backup* → *Clear* (shown when one is set): removes the
  `"bluetooth"` block, so messages go over Tailscale only, as when it names a computer that is
  not the Tailscale one; it says to restart AMC to stop listening.

## 2026-12-08 – untagged: a download button on the remote desktop

### Added
- Remote desktop: a download button (an arrow down) left of the upload one opens the
  computer's folders: its home first (on Windows, a drive list too), then where it was last;
  ↑ for the folder above, a full path typed and Enter. One click picks a file or a folder,
  a double click opens a folder or downloads a file; *Download* brings the pick here, a
  folder as `<name>.zip`, made in that computer's temp folder and removed once sent (its
  files together at most 500 MB). `remote.py`: `GET /api/list` (folders first, then files,
  each with its size and time), and `/api/download` taking a folder. The downloaded file
  keeps the name the computer gives it. Checked on a local test server (a folder, home,
  `/`, a missing folder, a relative path, a wrong token, a folder as a zip, a file, no zip
  left) and the real remote desktop page drawn in WebKitGTK with the window open.

### Changed
- The upload button by `+` is an arrow up into a tray, not the paperclip.

## 2026-12-08 – v5.3.0: uninstall.bat, and Claude Code installed into the user's folder

Brings, since v5.2.1, the two untagged fixes below (the link above Tasks with Tailscale alone,
the tab-switch gesture no longer pasting in a terminal) and:

### Added
- `uninstall.bat` / `uninstall.ps1` (Windows): with Agent Mission Control closed (it says so
  and stops when it is running from the folder), it lists and, after one `yes`, removes the
  desktop shortcut and the scheduled jobs when they point into the folder, `%TEMP%\amc-*`,
  and the folder itself, deleted from outside it once the script has ended (tried every 2 s
  for 3 minutes). Claude Code, Codex, Antigravity, Python, its modules, ImportExcel, the font
  and the AI tools' conversations stay. Not run on Windows yet (no PowerShell here).

### Fixed
- Windows: Claude Code installed from `+` → *New … session (install)* or `install.bat` went
  under `%HOME%\.local\bin` when another app had set HOME (Cadence sets
  `D:\Cadence\SPB_Data`), where AMC and `install.bat`'s PATH step look under
  `%USERPROFILE%\.local\bin`: AMC kept showing it as not installed, and `claude` was not a
  command. Both now run the installer with HOME set to the user's folder (for the installer
  only). Seen on a Windows PC with Cadence; the fix not yet run there.

## 2026-12-07 – untagged: the tab-switch gesture no longer pastes in a terminal

### Fixed
- Right button held and the wheel turned over a terminal pasted the clipboard into its
  session: Claude and Codex take the mouse, and the right press and release went to them, a
  right click, which pastes. The press over a terminal is now held back until the release and
  given to it then only when the wheel was not turned, so a plain right click there still
  does what it did. Checked with simulated events on a stand-in terminal that takes the mouse,
  in Linux's and Windows' order.

## 2026-12-07 – untagged: the link above Tasks with Tailscale alone

### Fixed
- The link above Tasks did not show on a computer set for Tailscale only (no `"bluetooth"` in
  `hud-config.json`), as on the Windows computer here. It shows when either is set: with
  Tailscale alone, the other's Tailscale address until a message brings its name, grey (with
  "remote access is off") while this computer's remote access is off, and the hover lists only
  the ways that are set. Checked with the four settings (none, Tailscale with remote access on
  and off, Bluetooth only).

## 2026-12-07 – v5.2.1: the link above Tasks names the way, Tailscale or Bluetooth

### Changed
- After the other computer's name, the link above Tasks shows how the latest message went, as
  an icon: a grid of dots for Tailscale, the Bluetooth rune for Bluetooth (hover for its name);
  before any message, the way `bt_send.py` tries first
  (Tailscale when its part of *Remote Access* is set). Its hover list gives each message's way
  in its own column (it was `(Tailscale)` after the tabs), and strikes through only the name
  when Bluetooth is not listening. (The tag was moved here from `3229e1a`, which showed the way
  as words.) Drawn in WebKitGTK: after a Tailscale message, after a
  Bluetooth one, and before any.

## 2026-12-07 – v5.2.0: the Bluetooth backup set in Remote Access

### Added
- `⚙` → *Remote Access* → *Bluetooth backup*: the other computer's Bluetooth address, the
  channel this one listens on and the one the other listens on, and *Save*, instead of
  editing `hud-config.json`. The address must be six pairs (AA:BB:CC:DD:EE:FF, saved in
  capitals) and the channels 1 to 30; an empty address turns the backup off. Sending uses it
  at once; listening on a new address or channel waits for AMC's restart, which it says.

### Changed
- *Remote Access* has the Tailscale part and the Bluetooth backup part apart, each with its
  own *Save* (was *Save other computer*); the heading no longer names `bt_send.py`.
- Checked: the setting against a stand-in `hud-config.json` (saved, the same again, a bad
  address, bad channels, only the other's channel, cleared), and the menu drawn in WebKitGTK.

## 2026-12-07 – v5.1.0: messages over Tailscale, and right button + wheel to switch tabs

Brings the two untagged releases below, since v5.0.0: `bt_send.py` over Tailscale first, with
Bluetooth as the fallback, the other computer's address and token pasted in `⚙` → *Remote
Access* (checked both ways between Linux and Windows: each sent and the other typed it in);
and the Vivaldi-style gesture, the right button held and the wheel turned to go to the next
or previous tab.

## 2026-12-07 – untagged: messages to the other computer's AMC over Tailscale, Bluetooth as the fallback

### Added
- `bt_send.py` goes over Tailscale first when `⚙` → *Remote Access* → *Other computer* is set
  (its Tailscale address and its remote access token, pasted by hand, kept as `"peer"` in
  `hud-config.json`), to the other AMC's phone page server (`/api/peer-message`, port 8770,
  the token as `X-AMC-Token`). It falls back to Bluetooth when the other AMC cannot be reached:
  not answering within 10 s, refusing the connection or the token, or too old for this. An
  answer from it, such as no tab of that name, comes back as it is, without trying Bluetooth.
  The tab is named, and woken first if it is hibernating, as with Bluetooth.
- *Remote Access* has *Copy this computer's token*, to paste on the other computer, and the
  other computer's address and token fields (the token field empty keeps the one saved; both
  empty forget it).

### Changed
- The header of a message from the other computer says how it came: `via bt_send (Tailscale)`
  or `via bt_send (Bluetooth)`. Messages over Tailscale count in the link above Tasks too,
  marked `(Tailscale)` in its list.
- Checked on one computer, two stand-in AMCs on 127.0.0.1 with the real server: delivered with
  the header, an unknown tab, a wrong token, nobody there with and without Bluetooth, and
  nothing set. Not yet between the two computers.

## 2026-12-07 – untagged: hold the right button and turn the wheel to switch tabs

### Added
- A mouse gesture, as in Vivaldi: with the right button held, the wheel goes to the next tab
  (down) or the previous (up), in tab bar order, skipping hidden and hibernating tabs as
  Ctrl+Tab does. It works anywhere in the window; the terminal under the mouse does not
  scroll meanwhile.

### Changed
- The right-click menus show when the button comes up, and not when the wheel was turned while
  it was held. WebKitGTK (Linux) sends the menu event on the press, so it is held back until the
  release; on Windows it comes after the release anyway. Checked with simulated events in a
  WebKitGTK test page, both orders; not yet with a real mouse.

## 2026-12-05 – v5.0.0: messages between two computers' AMCs over Bluetooth

Brings the five untagged releases below, since v4.22.1: `Session HUD/bt_send.py`, which sends a
message from a session here to a tab of the AMC on another computer over Bluetooth RFCOMM and
gets the answer back the same way; separate listening and sending channels (`"channel"`,
`"peerChannel"` in `hud-config.json`), checked both ways between Linux (11 / 8) and Windows
(8 / 11); and the link drawn above Tasks: two computers, the line coloured by how the latest
message went, a breathing dashed arrow each way a message travels.

## 2026-12-05 – untagged: the Bluetooth link above Tasks

### Changed
- The Bluetooth link picture moved from the tab bar to its own strip above Tasks, at the top
  of the left column (hidden with that column by ⇔). Checked in a WebKitGTK test page.

## 2026-12-05 – untagged: the Bluetooth link drawn in the tab bar

### Added
- Left of `+` in the tab bar, when `hud-config.json` names a Bluetooth peer: two computers
  (this one on the left) and the line between them, green when the latest message either way
  went through, red when it failed, yellow before any, grey and dotted (the name struck
  through) when this AMC is not listening. While a message is on its way, and for 3 s after, a
  breathing dashed arrow runs right (this computer sends) or left (it receives), both when both.
  Hover: both names, the channels and the latest 20 messages with their time, way, tabs and
  result. The other computer's name comes with its first message or answer (the answer now
  carries it); until then its address shows. The list is kept in memory, so a restart empties
  it. Checked: the data on a stub Api over TCP, and every state drawn in a WebKitGTK test page,
  with only the arrows changing between two snapshots half a second apart; not yet in the real
  window or on Windows.

## 2026-12-05 – untagged: Bluetooth works both ways (Linux 11 / 8, Windows 8 / 11)

### Fixed
- The note below had the cause wrong. With Windows listening on 8 and sending to Linux's 7,
  Windows still got WinError 10048, while it reached Linux's 8 and 11; nothing but AMC was on
  Linux's 7. Why channel 7 fails from Windows is not known. Linux now listens on 11: both
  directions worked (2026-12-05, a message each way between the two AMC CDC tabs), with Linux
  `"channel": 11, "peerChannel": 8` and Windows `"channel": 8, "peerChannel": 11`. README and
  `bt_link.py` now give that pair and say to avoid 7. Separate listen and send channels are
  still what makes the pair possible.

## 2026-12-05 – untagged: Bluetooth, each computer on its own channel

### Fixed
- `bt_send.py` from Windows failed with `WinError 10048` (address in use): Windows refuses to
  connect out to the RFCOMM channel it listens on itself, and both AMCs used channel 7 both
  ways. `"channel"` in `hud-config.json` is now only the one this computer listens on, and the
  new `"peerChannel"` the one the other listens on (it defaults to `"channel"`): set them
  crosswise, 7 and 8 on one, 8 and 7 on the other. Linux to Windows on channel 7 worked; Windows
  to a Linux listener on channel 8 worked (WinError 10048 gone). Both directions with the new
  settings not yet tried.

## 2026-12-05 – untagged: messages to the other computer's AMC over Bluetooth

### Added
- `Session HUD/bt_send.py "<tab name>" "<message>"`: a session messages a tab of the AMC on
  another computer, over Bluetooth RFCOMM (channel 7). This AMC sends it (`bt_link.py`), the AMC
  there types it into that tab, waking it first, headed `[message from <tab> on <computer> via
  bt_send; answer with: python "<its bt_send.py>" "<tab>" "<answer>"]`, and `sent` or what went
  wrong comes back. Set the other computer's address in `hud-config.json`, `"bluetooth": {"peer":
  "<address>"}`, on both, after pairing them. Only that address may connect. `amc_send.py`'s
  waiting part is now `drop()`, shared by both. Checked end to end over TCP in place of
  Bluetooth (sent, no such tab, other AMC not there, the answer line), and RFCOMM channel 7
  listening on Linux; not yet between two computers, nor on Windows.

## 2026-12-05 – v4.22.1: Windows, no conhost.exe left by each Antigravity usage read

Brings the two untagged releases below, since v4.22.0: AMC owns a hidden console, so the
Antigravity usage read no longer leaves a `conhost.exe` behind every 10 minutes (checked on
Windows: 4 reads from 02:22 to 02:52, still 1 `conhost.exe`), and each agy call AMC makes is
written to `amc-web.log`, to tell whether the agy window that flashes up comes from AMC.
Tagged on `6661b01`; its own CHANGELOG and README still show these as untagged.

## 2026-12-05 – untagged: AMC's agy calls written to amc-web.log (issue #6)

### Added
- Each time AMC runs agy, `Session HUD/amc-web.log` gets a line with the time to the
  microsecond: `agy usage read: agy pid <pid>` and `agy usage read: ended`, `agy models:
  started` and `agy models: ended`. A console window titled with agy's path flashed up on
  Windows and took the focus (issue #6, 01:25:43); its title is agy's, not AMC's
  `pythonw.exe`, and it came in a run where no console was being made, so it may be agy
  starting a copy of itself (its updater, say) rather than AMC. Its time against these lines
  tells which. Checked on Linux with a stand-in agy.

## 2026-12-05 – untagged: Windows, no conhost.exe left by each Antigravity usage read (issue #6)

### Fixed
- Windows: every Antigravity usage read (about every 10 minutes) left a `conhost.exe` under
  AMC's `pythonw.exe`, about 144 a day, and a window could show for a moment. pywinpty's ConPTY
  gives a process with no console one (`AllocConsole()`, then hides it) and frees it
  (`FreeConsole()`) when that pty closes; `pythonw.exe` has none, so when a usage read made the
  first pty, each read made a console and its `conhost.exe` stayed after the free. With an agy
  tab open its pty kept the console, which is why the 2026-11-11 watch saw no pile-up. AMC now
  gives itself a hidden console at start (and before each pty, should it be gone), so pywinpty
  never makes or frees one. Read from winpty-rs's `pty_impl.rs` as it was for pywinpty 3.1.0;
  not yet run on Windows. Ending that one `conhost.exe` by hand now ends AMC too.

## 2026-12-03 – v4.22.0: Shuffle for the background slide show

### Added
- Background image… → *Slide show of a folder* → *Shuffle*: a random order, every picture once a
  round, a new order each round, and never the same picture twice in a row. Ticking it starts a
  new order at once; unticking goes on by name from the picture shown. With one or two pictures
  the order stays by name. Checked with 3, 4 and 12 pictures over 199 seeds of 6 rounds, and
  ticked and unticked in a WebKitGTK test page, and by the user on Windows (2026-12-03).

### Fixed
- The slide show's Folder and Every boxes line up with the rest of the panel.
- v4.21.0's notes on the slide show: after a restart the last picture is shown again first (they
  said the next one), and it waits while the page is reported hidden, which a window merely
  covered by another may not be (README too, both languages).

## 2026-12-02 – v4.21.0: a background slide show, Hibernate in the right-click menu, hibernating tabs hidden

Brings the four untagged releases below, since v4.20.0: hibernating tabs hidden, Hibernate in
the Session Monitor's right-click menu, for several sessions at once with Terminate asking first
for a busy one, and a slide show of a folder as the background.

## 2026-12-02 – untagged: a slide show of a folder as the background

### Added
- ⚙ → *Theme ▸* → *Background image…* → *Source* → *Slide show of a folder*: the folder's
  pictures (png, jpg, gif, webp, bmp; not its subfolders) in name order, round and round. Type
  its path and press Enter, or *Browse…* (the system's folder dialog; not from the remote
  desktop page). *Every* sets the change, 1 to 60 minutes (5 at first); *Next ▶* changes it now.
  The picture shown is copied to `Session HUD/web/user-background-slides/` (not in git; the one
  before is removed), so the remote desktop page shows it too; the next is loaded whole before it
  is shown. No change in Relax mode or while the browser engine reports the page hidden. After a restart it shows
  the last picture again, then goes on. Fill, Size and Opacity work as for one picture. Checked in a WebKitGTK
  test page (3 pictures, changed every 5 s then, round to the first); *Browse…* and Windows not
  yet tried.

## 2026-12-02 – untagged: Hibernate for several sessions, Terminate asks first

### Added
- Right-click → *Hibernate* with several rows picked: "Hibernate 2 of 3 sessions" puts all
  those that can sleep to sleep; the rest are skipped, each with its reason under the Session
  Monitor ("hibernating: A, B · C: Keep awake is ticked").

### Changed
- *Hibernate* now refuses, as the 30-minute hibernation always did, a session ticked *Keep
  awake* (one running a `/loop` or a reminder) and one with a command it started still running.
  Checked on a stub Api with a real child process.
- *Terminate* on a session that is busy or waiting on you asks first, in the menu ("⚠ A is
  busy: click again to terminate"); a second click ends it. An idle one ends at once, as before.
  A line now parts *Hibernate* from *Terminate*. Not yet clicked in the real window.

## 2026-12-02 – untagged: Hibernate in the right-click menu

### Added
- Session Monitor, right-click → *Hibernate*: an idle tab of this window goes to sleep now
  instead of after 30 idle minutes, freeing its memory (about 150 MB); a double-click on its row
  wakes it. Greyed out for a session that is busy or waiting, already asleep, outside this
  window, a discussion, or with several rows picked. Refused, with the reason under the Session
  Monitor, for a new Codex or Antigravity tab whose conversation is not found yet. Checked on a
  stub Api (idle: closed and asleep; busy: refused); not yet clicked in the real window.

## 2026-12-02 – untagged: hibernating tabs hidden

### Changed
- A hibernating tab is hidden: no tab in the tab bar (it was dimmed, in italics, with a `z`)
  and no pane; the panes beside it share its space. A double-click on its row in the Session
  Monitor wakes it, as before, into the focused pane; a message from a chat box or
  `amc_send.py` still wakes it too. If waking fails, the error shows under the Session Monitor,
  since its terminal is hidden. With every session asleep, the empty window says to wake one
  from the Session Monitor. Not yet run in WebKitGTK or WebView2.

## 2026-12-02 – v4.20.0: a background image of your own

### Added
- ⚙ → *Theme ▸* → *Background image…*: a picture of your own over the window, see-through,
  with how it fills the window (Fill, Fit, Stretch, Centre, Tile), its size (10–300 %, for
  Centre and Tile) and its opacity (0–100 %, 15 % at first). Clicks go through it and the menus
  stay above it. The picture is saved as `Session HUD/web/user-background.<ext>` (png, jpg,
  gif, webp or bmp, up to 20 MB; not in git), so the remote desktop page shows it too; the
  settings are kept on this computer, as the theme is. Not shown in Relax mode, whose camp is
  a picture already. Checked in a WebKitGTK test page; not yet on Windows.

## 2026-12-02 – v4.19.2: Relax mode: no green over the map in a weather change, no people on the wall

### Fixed
- Relax mode, a change of weather on Windows: the whole map turned a translucent green, with
  only the sky's top strip clear. The fade drew the old weather's picture, then the new one
  growing clearer over it; WebView2 had left the old one's canvas blank, so the green under
  it showed through. Now the new picture is drawn whole and the old one fades out over it:
  a blank old one only loses the fade. A snow-to-clear fade in a WebKitGTK test page looks
  as before. Not yet checked on Windows itself.
- Relax mode, a walled city or town: a session's person could stand on the wall. The wall
  kept out of a session's building only, up to 0.16 of a plot in front of it, but its person
  stands and strolls up to 0.19 in front and up to 0.54 to each side, and is drawn over
  everything. The wall now also keeps out of the strip in front of each session's building
  (0.92 of a plot to each side, 0.5 forward), so it passes in front of the person. Checked in
  a WebKitGTK test page with 17 sessions at 2189 messages (Medieval City): before, one person
  stood on the wall; now none. A town's palisade and a metropolis's walls move the same way.
- README: the v4.19.1 row said the walks were off on Linux; they are off on every system
  (both languages).

## 2026-12-02 – v4.19.1: Relax mode's map drawn again on Windows when the window's picture is emptied

Also brings the six untagged releases below, since v4.19.0 (2026-11-25): the canvas probes in
Send feedback, a lost canvas remade, the page reloaded after its web process ends, a third of the
CPU in Relax mode and every session shown zoomed out, the night reaching the window's top, and
the walks switched off.

### Fixed
- Relax mode on Windows: the map turned plain green, with the map showing only in squares
  around the people and animals (after a Task Manager window had covered it). WebView2
  emptied the window's own canvas (`#relax-canvas`); the green is `#relax`'s background. The
  map's off-screen picture was still there, so only the squares drawn again five times a
  second came back. `keep()` (v4.18.x) only remade the off-screen canvases. Now, on Windows,
  every 2 seconds and when the window gets the focus, a see-through middle of that canvas
  (it is always filled) makes the whole picture drawn again; so does a `contextrestored` on
  the map's, night's and lights' canvases.
- ⚙ → *Send feedback…*: the `relax canvases:` line adds the window's canvas (size, the
  colour at its middle, LOST) and `redrawn N`, how many times it was drawn again.
- Checked in a WebKitGTK test page set to a Windows user agent, the canvas emptied at 6 s:
  before, 24.0% of the window plain green 3 s later, the same squares as on Windows; now
  0.0%. Not yet checked on Windows itself.
- README: Relax mode, the map drawn again on Windows (both languages).

## 2026-11-25 – untagged: Relax mode: the walks switched off, and less CPU on Linux

### Changed
- Relax mode: the people's walks along the streets and their hiding behind what stands in
  front of them (v4.18.0) are switched off (`WALKS = false` in `relax.js`); an idle person
  strolls in front of its building, as in v4.17.1. Since they came, WebKitGTK's web process
  crashed six times today in Relax mode (SIGILL, SIGSEGV), and it used much more CPU.
- Relax mode: the off-screen canvases are kept in memory (`willReadFrequently`, v4.18.5) on
  Windows only, where WebView2 had left them blank. In WebKitGTK it made the drawing about
  five times as costly.
- Measured in a WebKitGTK window on a test page (a town of 851 messages, 7 sessions and 3
  stopped, 1344x1324), the web process's CPU with `top`: v4.17.1 2.6–2.8%; before this change
  19–21%; walks off only 14–16%; walks off and no `willReadFrequently` 2.8–3.4%. Whether the
  crashes stop is not known yet. Made by AMC Relax Mode.
- README: Relax mode, the person by its building (both languages).

## 2026-11-25 – untagged: Relax mode's night reaches the top of the window

### Fixed
- Relax mode at dusk and at night: with the view reaching above the sky's top (a squarish
  window, since zoomed out shows every session), a strip at the top kept the daytime sky
  blue. The map's own night layer was cleared from the map's top, but it has nothing above
  the sky's top; it is now cleared from there, so the strip gets the night colour as the
  area round the map does. Made by AMC Relax Mode, checked at 1344x1324 at 17:30.

## 2026-11-25 – untagged: Relax mode uses a third of the CPU, and shows every session

### Changed
- Relax mode's people hidden behind what stands in front of them cost about 4 times the
  drawing time (on a 15-session city, 109 ms of each second against 25 before the walkers):
  each redrawn person repainted about 14 overlapping buildings into a mask canvas resized
  every time. Each building is now cut out of the finished picture once, the first time
  someone comes near it, and its box shrunk to its real shape. A person then gets only the
  one or two cut-outs over it, and no canvas is made or resized per frame; boats are
  skipped. 109 -> 34 ms each second. The first redraw after a new picture is about 100 ms
  longer.
- Fully zoomed out, the window holds every building and its name. Before, up to a quarter
  of the camp's width could be cut at the sides (v4.15.1), so a camp with many sessions lost
  the ones at its edges. A narrow window draws the camp smaller, and a tall one shows more
  sky. The view is anchored at the top.
- Both made by AMC Relax Mode.

## 2026-11-25 – untagged: the page comes back after a crash; Custom colours reach the terminals

### Fixed
- Linux: when the page's web process ended (WebKitWebProcess crashed with SIGILL three times
  today, each time in Relax mode), the window stayed blank until AMC was restarted. AMC now
  loads the page again a second later (`web-process-terminated`) and logs
  `page: its web process ended (<reason>), loading it again`. Tested by killing a stub
  window's own web process.
- Every load of the page after the first (that reload, or WebView2's own after its renderer
  crashed on Windows) gets each terminal's kept output back, and the drop hook again. Before,
  the terminals started empty.
- ⚙ → Theme → Edit colours…: a change did not reach the terminals. xterm.js redraws only
  when `options.theme` is another object, and the palette changed Custom's own one;
  `termTheme()` now gives a copy.
- ⚙ → Send feedback…: the issue's title is only `Problem in AMC <version>`; the errors stay
  in the body.
- Relax mode's report no longer makes a 5080x2050 test canvas (about 42 MB) for each new
  picture; the small one stays.

## 2026-11-25 – untagged: Relax mode remakes a lost canvas

### Fixed
- Relax mode on Windows: the probes showed `bg 1800x1350 0,0,0,0 LOST`. The flat world
  now draws (v4.18.5's in-memory canvases), but the warped picture's canvas, kept from one
  picture to the next, had its context lost, so the camp stayed blank. Each kept canvas
  (flat, bg, view, the night and lamp layers, the hiding mask, the weather fade's copy) is
  now made again when its context is lost (`keep`), and redraws when the browser gives one
  back. A bg lost after it was drawn is drawn again, at most once in 5 seconds. The report
  line adds `remade N`, the number of canvases made again. Made by AMC Relax Mode; the lost
  path is not yet run on Windows.

## 2026-11-25 – untagged: Relax mode's canvas probes in Send feedback

### Changed
- The `relax canvases:` line in ⚙ → *Send feedback…* now has three more probes, for the
  Windows camp drawn without its map (still blank on v4.19.0):
  - `flat after fill r,g,b,a`: flat's centre right after its ground fill.
  - `small ok|blank`: a new 100x100 canvas filled red and read back.
  - `big ok|blank`: the same for a new 5080x2050 canvas, freed straight after.
  They run once per new picture of the camp. Made by AMC Relax Mode.

## 2026-11-25 – v4.19.0: your own colours

### Added
- ⚙ → *Theme ▸* → *Edit colours…*: a palette for your own theme, *Custom*. *Start from*
  copies one of the themes; each of its colours is then one row with a swatch, a name and
  its hex. There are 15 for the window (Background, Headers and menus, Lines, Accent, Text,
  Second text, Dim text, Activity graph, Current tab, Tab that needs you, Busy, Waiting,
  Idle, Ended, Errors) and 4 for the terminals (background, text, cursor, selection; the 16
  ANSI colours stay the starting theme's). A click on a swatch opens the system's colour
  picker, and the window and the terminals follow as you pick. Custom is listed with the
  other themes and kept in this computer's page storage (`amc-custom-theme`), as the theme's
  name is. Done, Esc or a click outside closes it.
- README: Theme describes it (both languages).
- Versions: `v4.19.0`.
- Tagged `v4.19.0`.

### Known
- Drawn on a stub page in Firefox (from Solarized Dark, Accent changed: the page followed);
  not yet run in the real AMC's WebKitGTK or WebView2 colour pickers.

## 2026-11-25 – v4.18.5: Relax mode's map on Windows

### Fixed
- Relax mode on Windows drew a camp without its map (only flat green, the people and the
  labels). The v4.18.3 report showed why: `flat 5080x2050 0,0,0,0; bg 1800x1350 0,0,0,0`, so
  drawing into the two off-screen canvases did nothing, with no error and no lost context.
  WebView2, with many terminal tabs using the graphics card too, likely gave them no memory.
  Every off-screen canvas's context (flat, bg, the night and lamp layers, the front fences,
  the shadows' outlines, the hiding mask, the weather fade's copy) is now made with
  `willReadFrequently: true`, so it is kept in memory instead of on the card; the
  canvases on screen are unchanged. The flat world canvas (about 41 MB) is freed right
  after it is warped; the report takes its entry just before that.
- Versions: `v4.18.5`.
- Tagged `v4.18.5`.

### Known
- Made by AMC Relax Mode and checked in Firefox on a stub page (a village and a city draw
  fully; a redraw about 10% slower); not yet run in WebView2. The next Send feedback from
  Windows tells whether flat and bg are drawn.

## 2026-11-25 – v4.18.4: developer mode's Update on a Chinese Windows

### Fixed
- Developer mode's ⚙ → *Update* stayed at *reading GitHub…* on a Chinese Windows. git's
  output (UTF-8; the commit `afe5343 v4.7.0: a tidier ⚙ menu` is among the 30 listed) was
  read in Windows' code page, cp950, which cannot decode `⚙`, so `update_commits` failed and
  the page had nothing to catch it. git's output is now read as UTF-8 (`_run_git`), and a
  failed list shows its error instead of *reading GitHub…*.
- Versions: `v4.18.4`.
- Tagged `v4.18.4`.

### Known
- Checked on Linux (the 30 commits read as UTF-8, and cp950 fails on that byte as on
  Windows); not yet run on Windows. A Windows copy in developer mode gets this by turning
  developer mode off, pressing *Update*, then turning it on again.

## 2026-11-25 – v4.18.3: Relax mode's canvases in Send feedback

### Added
- Relax mode: after each new picture of the camp, one line in the page's errors (replaced
  each time, so ⚙ → *Send feedback…* always shows it): `relax canvases: flat WxH r,g,b,a;
  bg …; view …; dpr … res … zoom …`. That is each canvas's size and the colour at its middle
  (`0,0,0,0` is blank), ` LOST` when the browser lost it, and `unreadable: …` when it cannot
  be read. To tell where the Windows camp loses its map: the world canvas (flat), the warp
  (bg) or the copy to the window (view). Feedback no longer says *No errors were recorded*
  once Relax mode has drawn.
- Versions: `v4.18.3`.
- Tagged `v4.18.3`.

## 2026-11-25 – v4.18.2: caught page errors listed in Send feedback

### Changed
- An error caught in the page (Relax mode's part of a refresh, the first refresh, the first
  task read; v4.18.1 only logged them to the console, which pywebview's window does not show)
  is now kept with the page's other errors (`amc.logError`), with the file and line it was
  thrown at, so ⚙ → *Send feedback…* lists it. For the Windows camp drawn without its map.
- Versions: `v4.18.2`.
- Tagged `v4.18.2`.

## 2026-11-25 – v4.18.1: Relax mode draws a village and a town again; the page keeps updating

### Fixed
- Relax mode (v4.18.0): a camp in the Village or Town era was not drawn (it stayed at its
  first picture). The walkers' new `route(a, b)` had the same name as the roads' `route({a,
  c1, c2, b}, placed)`, replacing it, so drawing a village's or a town's paths threw. Renamed
  `wayRoute`. City and later eras do not draw those paths, so they were not affected.
- The page stopped updating for good when Relax mode's drawing threw on its first refresh:
  `init()` awaited that refresh before starting the timers, so the Session Monitor stayed at
  *No active sessions*, the tasks never loaded and the camp kept its first picture. The
  timers now start first, the first refresh and task read have a catch, and Relax mode's
  part of each refresh is in a try/catch (logged as `relax:`).
- Versions: `v4.18.1`.
- Tagged `v4.18.1`.

### Known
- The rename was verified by AMC Relax Mode on a stub page (camp 0, 300, 816, 1939); the
  page fix is not yet run in the real AMC. A Windows camp in the City era drawn without its
  map (from before v4.18.0) is not explained by this and is still open.

## 2026-11-25 – v4.18.0: Relax mode: people walk the streets, hibernating sessions asleep

### Added
- Relax mode: an idle or hibernating session's person, after sitting by its door 20 to 40
  seconds, walks along the streets (the shortest way, over bridges and through gates) to
  anywhere on them, looks round 2 to 7 seconds and walks home the same way. Not at night
  (20:00 to 5:30) or in the rain. A new status (busy, waiting) calls it home along the
  streets first. A camp without streets keeps the stroll in front of the building.
- Relax mode: what stands nearer the camera (a building and its yard, a tree, a lamp, the
  wall and its towers, the wharf's ships and goods) hides a person or an animal behind it.

### Changed
- Relax mode: a hibernating session's building has no light round it at night and, in a
  city or a metropolis, dark windows; its sign shows *hibernating* in pale purple (#b48cff,
  the HUD's colour for it).
- README: Relax mode, the people's walks and hibernating sessions (both languages).
- Versions: `v4.18.0`.
- Tagged `v4.18.0`.

### Known
- Redrawing takes a little longer (the streets are made into a net each time): in the test
  page a city 322–367 ms → 368–398 ms.

## 2026-11-25 – v4.17.1: the due-date calendar starts on Sunday

### Changed
- Task Manager's due-date calendar: weeks start on Sunday (`Su Mo Tu We Th Fr Sa`), not Monday.
- README: Due date says so (both languages).
- Versions: `v4.17.1`.
- Tagged `v4.17.1`.

## 2026-11-25 – v4.17.0: messages to a hibernating tab (amc_send.py)

### Added
- `Session HUD/amc_send.py "<tab name>" "<message>"`: sends a message to an AMC tab, waking
  it first when it is hibernating. SendMessage cannot reach a hibernating session (its process
  and messaging socket are gone, so ListAgents does not list it). The message is left in
  `Session HUD/inbox/`; the running AMC checks it every second (`_inbox_loop`), and `send()`
  wakes the tab in the same conversation, waits for its prompt and types the message in,
  headed `[message from <sender tab> via amc_send]` (the sender found by walking up from the
  command's process to a tab's). Prints `sent` or what went wrong (`no '<name>' in
  agents.json`, `that is this session`, `AMC is not running`); exit code 0 only when sent.
  Waits up to 150 s; a message no AMC picked up is removed, so a later AMC does not send it late.
- `.gitignore`: `Session HUD/inbox/`.
- README: Hibernating explains amc_send.py and the `~/.claude/rules/` rule that lets Claude
  sessions use it on their own (both languages).
- Versions: `v4.17.0`.
- Tagged `v4.17.0`.

### Known
- Tested with stand-in tabs (sent, unknown tab, to itself, no AMC); not yet run in the real
  AMC, and not on Windows. Codex and Antigravity sessions do not read the Claude rule.

## 2026-11-23 – v4.16.1: no hibernating with a background command, and Keep awake

### Changed
- Hibernating: a session with a command still running in the background no longer
  hibernates, so the command is not ended with it. Before, a build or download Claude left
  running in the background (its turn over, so idle) was ended after 30 minutes. Told by any
  process under the session's that started a minute or more after its tab (`started_since`),
  so a launcher's node or an MCP server there from the start does not count; read from
  `/proc` on Linux and with Toolhelp32 / GetProcessTimes on Windows.
- Right-click menu → *Keep awake* (☑/☐): the session never hibernates, for one running a
  `/loop` or a reminder, which AMC cannot see. Saved as `"keepAwake": true` in `agents.json`.
- README: Hibernating lists what does not hibernate, and that the Task Scheduler jobs and
  `/schedule` are not affected (both languages).
- Versions: `v4.16.1`.
- Tagged `v4.16.1`.

### Known
- Tested on Linux with real processes (a command started later counts, the launcher's own
  child does not) and with stand-ins for the rest; the Windows process read is not yet run on
  Windows, and the menu item was not drawn on a test page.

## 2026-11-23 – v4.16.0: hibernating tabs, and no conhost.exe left behind on Windows

### Added
- Hibernating tabs: a tab's session idle for 30 minutes (status idle, so not busy or waiting
  on a question, and nothing typed into it) has its process ended to free its memory, about
  150 MB per Claude session. The tab stays, dimmed and in italics with a small `z`, with a
  line in its terminal saying so; the Session Monitor lists it as *hibernating* (purple).
  - A click on the tab or its pane wakes it: the same conversation starts again
    (`claude --resume`, `codex resume`, `agy --conversation`). The remote desktop does the
    same; the Session Monitor wakes it on a double-click.
  - Phone page: hibernating sessions are listed under *Hibernating*; picking one wakes it.
  - Text sent to it from a chat box (for example *to Task Reminder*) wakes it first.
  - Terminate on a hibernating session closes its tab.
  - Not hibernated: a new Codex or Antigravity tab whose conversation is not found yet (it
    would start afresh), and tabs that are not `agents.json` sessions.
- Checked every 30 s (`_hibernate_loop`, `HIBERNATE_AFTER` in `amc_web.py`).

### Fixed
- Windows: the `conhost.exe` leak of the Antigravity usage read was still there: 432 left
  (7.2 GB) after about 3 days, one every 10 minutes, all children of `amc_web.py`. pywinpty's
  own reader thread holds the pty, and its read waits for output that never comes once the
  hidden `agy` is gone, so the pty and its console host stayed. `close()` cancels that read
  once and can miss it. `free_pty()` now cancels it every 0.1 s until the thread ends (5 s at
  most), so the pty is freed. Linux is unchanged.
- Windows: closing a tab (×, Terminate, hibernating) left its `conhost.exe` the same way; it is
  now closed and freed too.
- Relax mode's camp counted a hibernating session's messages twice; once now.
- README: Hibernating, under Working in the window (both languages).
- Versions: `v4.16.0`.
- Tagged `v4.16.0`.

### Known
- Tested with stand-ins only (hibernate, wake, terminate, the tab and Session Monitor drawn
  on a test page); not yet run in a real window or on Windows.
- While hibernating a session gets no messages from other sessions, and a question it was
  waiting on or a `/loop` it ran is gone.
- A window still pops up on Windows every 10 minutes, likely started by `agy` itself (the
  usage read or `agy models`); not yet found.

## 2026-11-23 – v4.15.1: Relax mode: a smaller wall, a closer view, a larger bay

### Changed
- Relax mode: a town's palisade, a city's wall and a metropolis's old wall go round the 5
  sessions' buildings nearest the plaza only; the rest stand outside it (before: round them
  all, e.g. all 12 in a test city).
- Relax mode: zoomed all the way out, the camp fills the window's height from its highest roof
  down instead of from the mountains' tops, leaving up to a quarter of its width out at the
  sides (a tenth before). In a 1644×1146 window the sky goes from about 30% of the height to
  about 10%.
- Relax mode: the bay is about 10% larger (840×420 instead of 760×380), its wharf with it. A
  building whose place is now on the water or too near it is placed again; one moved there
  with Rearrange goes back to its own place.
- README: Relax mode, the wall and the view (both languages).
- Versions: `v4.15.1`.
- Tagged `v4.15.1`.

## 2026-11-22 – v4.15.0: Relax mode: a bay, a wharf and modern ships

### Added
- Relax mode: the camp's bottom-left corner is a bay of the sea, with a beach round it; the
  river runs into it. Buildings, trees, streets and the wall keep off it as they do the river,
  and a building moved onto it goes back to its own place.
- Relax mode: a wharf along the bay from a village on. It stands above the water: its side
  facing the camera drops down to it, a wooden one on posts, a stone one in courses, wet at the
  foot.
  - Village: a wooden wharf, 2 piers, fishing boats and rowboats, a pile of goods.
  - Town: a stone quay, 3 piers, a moored sailing ship, goods, a warehouse on a stone platform
    out over the water.
  - Medieval City: as a town's, with 4 piers, two ships and the medieval warehouse.
  - Metropolis: a concrete quay and piers, an ocean liner and a container ship, tugs and
    speedboats, stacks of shipping containers.
- Relax mode: a metropolis's river landing has a speedboat and a tug instead of a rowboat and
  a sailing ship.
- Pictures: ship-liner, ship-cargo, boat-tug, boat-speed and dock-cargo (Watercraft Kit),
  dock-goods and dock-goods-b (Survival Kit).
- README: Relax mode, the bay and the wharf (both languages).
- Versions: `v4.15.0`.
- Tagged `v4.15.0`.

### Known
- Redrawing takes about as long as before: in the test page a city 320–360 ms (v4.14.2:
  350–403 ms).

## 2026-11-20 – v4.14.2: Relax mode: a lower camera, a stronger perspective

### Changed
- Relax mode: the camp is seen from lower down and its far side closes in more: the ground at
  about 26 degrees instead of 38 (squashed up and down by 0.72 more), the far side drawn at
  36% of the near side's width instead of 55% and 55% of its height instead of 75%.
- Relax mode: zoomed all the way out, the view starts just above the mountains' tops and may
  leave a tenth of the camp's width out at the sides (empty ground), so less sky shows; in a
  window taller than the map, the map's bottom stays at the window's and the sky's colour
  fills the top.
- Relax mode: a double-click on a name sign is for that sign's building, even where a
  building in front covers the one behind.
- README: Relax mode, the perspective (both languages).
- Versions: `v4.14.2`.
- Tagged `v4.14.2`.

### Known
- Redrawing (when a session's status changes) takes a little longer: in the test page a city
  349 ms → 427 ms, a metropolis with 20 sessions 299 ms → 342 ms.

## 2026-11-20 – v4.14.1: Relax mode: a Rearrange button

### Changed
- Relax mode: buildings move only after ✥ *Rearrange* (top right of the camp) is clicked; it
  turns into a green ✓ *Done*, which ends it. Otherwise dragging a building moves the map, as
  dragging anywhere else does.
- Relax mode: while rearranging, ↺ *Reset all* beside it (once any building was moved) puts
  them all back. Right-click → *Reset place* still puts back one.
- README: Relax mode, the Rearrange button (both languages).
- Versions: `v4.14.1`.
- Tagged `v4.14.1`.

## 2026-11-20 – v4.14.0: Relax mode: move the buildings, a harbour and boats

### Added
- Relax mode: drag a session's building to move it (after 6 pixels, so a click and a
  double-click are as before; dragging elsewhere still moves the map). While dragging, a ring
  under the pointer shows where it goes, green where it can stand, red on the water, off the
  map or on another session's building; dropped there it goes back, with a message. The
  other buildings keep their places (the moved one's old spot is left empty); the paths, a
  town's palisade, a city's wall and the houses and stalls round it are laid out anew round
  it. Kept per computer (`amc-relax-places` in the window's storage), by session.
- Relax mode: right-click on a building you moved → *Reset place* puts it back where it was
  laid out.
- Relax mode: a landing from a village on, on the river bank nearest the plaza with room on
  land (in a city, on the road along the river): a wooden pier, a rowboat tied to it, and
  from a town on a moored sailing ship sized to the river.
- Relax mode: boats on the river, rowing slowly up and down and turning with it: a rowboat in
  a village, two in a town and a city; in a metropolis and a megacity three, fishing boats
  and small sailing boats. Pictures from Kenney's *Watercraft Kit* (CC0): `boats.png`,
  `rowboat.png`, `ship-moored.png`, `fishing-boat.png`.
- Relax mode: the era called City is shown as *Medieval City*.
- README: Relax mode, moving buildings, the landing and the boats (both languages).
- Versions: `v4.14.0`.
- Tagged `v4.14.0`.

### Fixed
- Relax mode: a city's wall no longer stands on the river where it crosses it at a slant; it
  stops at each bank with a round tower there (a town's palisade: a tall post).
- Relax mode: a picture drawn at start before the pictures had loaded (fields and roads, no
  buildings) is drawn again once they are in; since `v4.11.3` it could stay until the next
  change, and a weather fade then started from it, the buildings showing only faintly.

## 2026-11-16 – v4.13.0: Relax mode: a town's palisade, a metropolis's old wall

### Added
- Relax mode: a town has a palisade on the same outline as a city's wall, found between its
  buildings: pointed stakes, lower than the stone wall (24 against 40), no towers; where a
  road or the river crosses it, a gate of two tall posts and a beam.
- Relax mode: a metropolis and a megacity keep the old city wall's gates whole (the arches,
  and the gatehouse towers by the avenues, roofed), with about six stretches in ten of the
  rest still standing, broken down to uneven heights, and one corner tower in two, unroofed.
- README: Relax mode, the walls by era (both languages).
- Versions: `v4.13.0`.
- Tagged `v4.13.0`.

### Known
- The low broken stretches in a metropolis are pale against its grey ground; the towers and
  gates stand out.

## 2026-11-16 – v4.12.0: Relax mode's city: a stone wall, cobbles and the square

### Added
- Relax mode: a city's wall. Stone walls with a walk and merlons, a gate arch over every road
  and over the river, a gatehouse tower each side of an avenue and a round tower with a tiled
  roof at each corner, standing up after the perspective warp, depth-sorted with the buildings
  and with shadows. Its outline is found between what stands, never on a building: in 72
  directions from the plaza, just out beyond the buildings there, the cheapest closed ring,
  then straightened into runs and corners. The flat strip along the map's edges is gone.
- Relax mode: a city's streets are cobbled and its plaza paved with flagstones (the medieval
  kit's textures, `tex-street.png`, `tex-brick.png`, `tex-roof.png`, about 17 KB); a
  village's dirt paths get a darker edge.
- Relax mode: the sessions' buildings round the fountain. Only the avenues run within 330 of
  the plaza, and the places round it, as near as a building's ground is off the paving and
  the streets, are offered first; the rest go nearest first. Small town houses, market stalls,
  trees and lanterns fill the rest of the square's edge in a city.
- Relax mode: a city's street lights are medieval lanterns (`lantern-post.png`, made by
  `relax_art.py`): a timber post on a stone foot with an iron bracket and a lantern. At
  night a lamp lights a pool on the ground under it and glows warm, behind what stands in front.

### Changed
- Relax mode: every session's building moves once, to the new places round the square.

### Fixed
- Relax mode: the animals and paddocks could move between the first draw and the next (their
  random numbers depended on which pictures had loaded), so the view jumped once.
- README: Relax mode's city (both languages).
- Versions: `v4.12.0`.
- Tagged `v4.12.0`.

### Known
- A full redraw of a city in real WebKit takes about 195–207 ms (about 145 ms before), the wall's
  share; a town's is unchanged.

## 2026-11-13 – v4.11.3: Relax mode switches in at once

### Fixed
- Switching to Relax mode drew the whole camp anew every time (ground, roads, buildings,
  perspective and shadows), about 0.4 s on a test page and longer on Windows, even when
  nothing had changed. The last picture now shows at once; it is drawn anew a moment later
  only if what it shows changed meanwhile (a session's status, the count, the weather). The
  first switch after a start still loads and draws it all, about 0.9 s on a test page.
- README: Versions (both languages).
- Versions: `v4.11.3`.
- Tagged `v4.11.3`.

### Known
- Measured on a test page with a City of 16 sessions; not yet on Windows.

## 2026-11-13 – v4.11.2: no fireworks at every start

### Fixed
- Relax mode: the fireworks for a new era went off at every start of AMC, seen on Windows.
  For a moment after a start the camp's count can be low while the sessions are still read,
  and that lower era was kept, so the real count right after looked like a new era. Only the
  highest era reached is kept now; the fireworks still go off once when a new one comes.
- README: Versions (both languages).
- Versions: `v4.11.2`.
- Tagged `v4.11.2`.

### Known
- Tried on a test page (a count dropping to 0 and back after a start, then a real new era);
  not yet restarted on Windows.

## 2026-11-13 – v4.11.1: no usage shown at 0%

### Changed
- Usage: a limit at 0% (as shown, so under 0.5% too) has no pie, no bar and no line of
  text, and a tool whose limits are all at 0% (such as Codex at 0% of its 30 days) is not
  shown at all, until it is used. Claude's block and week totals stay, as they are not
  limits; Antigravity still says it is reading its `/usage` until it has.
- README: Usage, Versions (both languages).
- Versions: `v4.11.1`.
- Tagged `v4.11.1`.

## 2026-11-13 – v4.11.0: font size and panel heights

### Added
- ⚙ → *Font size* with − and + (9 to 24, the menu stays open), and Ctrl+Shift+= /
  Ctrl+Shift+- / Ctrl+Shift+0 (14) in a terminal: the text size of all the terminals, kept
  for next time in this window. Plain Ctrl+- is left to the program (Claude Code's undo).
- A bar under the usage: dragging it gives the usage more or less room than the session
  list, in a column of its own and under the tasks.
- With the Session Monitor under the tasks, a bar above it sets its height.
- A double-click on either bar gives back the height it had; both are kept for next time.
- README: Font size, Heights, Versions (both languages).
- Versions: `v4.11.0`.
- Tagged `v4.11.0`.

### Known
- Tried on a test page; not yet in the real AMC window, and Ctrl+Shift+= not with every
  keyboard layout.

## 2026-11-13 – v4.10.1: the MIT license

### Added
- `LICENSE`: Agent Mission Control is under the MIT license, from this version on. xterm.js
  (MIT) and the Relax mode pictures (CC0) keep their own licenses.
- README: License, Versions (both languages).
- Versions: `v4.10.1`.
- Tagged `v4.10.1`.

## 2026-11-13 – v4.10.0: Send feedback fills in the issue

### Added
- ⚙ → *Send feedback…* opens the new GitHub issue already filled in, for someone who meets a
  problem we never saw and would not know how to describe it: a title from the last error,
  three simple questions (what were you doing, what did you expect, what happened), then
  what AMC saw: this run's errors in `amc-web.log` (whole tracebacks; a tab that could not
  start; a tab that quit within 15 s, with its tool's last lines), the error boxes and
  script errors shown on screen, an earlier run's errors, and the version, system, Python
  packages, tool versions, session count per tool, layout and settings.
- Left out: the remote token, session names (each becomes its tool), what was typed or
  shown in a tab, the command line a tab was started with, and the home folder's name. The
  remote servers' dropped connections are not counted as errors. Nothing is sent from AMC:
  the person reads it and submits it on GitHub. On the remote desktop, the other computer
  fills it in and this one's browser opens it.
- README: Send feedback, Versions (both languages).
- Versions: `v4.10.0`.
- Tagged `v4.10.0`.

### Known
- Tried with this computer's real settings and log, and on a test page; not yet opened from
  the real AMC window, on Windows, or from the remote desktop.

## 2026-11-12 – v4.9.0: the brief Session Monitor under the task list

### Added
- With both ⓘ on, the Session Monitor moves under the task list, above the box to Task
  Reminder, and its own column and bar go, so the panes get that room. There a tool's name
  has its own line with its limits under it, and a session's name sits beside a short
  activity line and its status. A Tasks column narrower than 300 px is widened to that
  meanwhile (not saved). Turning either ⓘ off puts it back in its column.

### Fixed
- Brief usage: the bars of all the tools line up in columns, and a percent no longer wraps
  under its bar; a long tool or limit name ends in `…`.
- The session list's ⓘ is at the right end of its head, under the Session Monitor's.
- Brief session list: one line per session, the name (18 characters), the activity line and
  the status side by side, with no gap between them.
- README: Session Monitor, Versions (both languages).
- Versions: `v4.9.0`.
- Tagged `v4.9.0`.

### Known
- Seen on test pages, not yet in the real AMC window.

## 2026-11-12 – v4.8.0: fewer details in the Session Monitor

### Added
- ⓘ at the right of *Session Monitor*: the usage as one line per tool, each limit a short bar
  with its percent (yellow from 70%, red from 90%, as the pies), in place of the text and
  the pies.
- ⓘ beside *Session* in the session list: only the name, its activity line and the status;
  the id and pid, 5h Tok, Up and Updated are hidden.
- Each lights up while on, as Tasks' clock does, and is kept for next time in this window.
- README: Session Monitor, Versions (both languages).
- Versions: `v4.8.0`.
- Tagged `v4.8.0`.

### Changed
- Session list: the activity line under a name is at most 160 px long instead of the whole
  column.

### Known
- Seen on test pages, not yet in the real AMC window.

## 2026-11-12 – v4.7.1: session names no longer cut short

### Changed
- Session list: a session's name and its id use the whole Session column; the activity line
  that took about 110 px beside them is a 12 px strip under them, stretched to the column's
  width. Names like *Session Manager* and the `(pid …)` part show in full; each row is about
  6 px taller.
- README: Versions (both languages).
- Versions: `v4.7.1`.
- Tagged `v4.7.1`.

### Known
- Seen on a test page, not yet in the real AMC window.

## 2026-11-12 – v4.7.0: a tidier ⚙ menu

### Changed
- ⚙: *Session Monitor* is no longer under Layout, where it looked like a third layout next to
  Office and Relax; it is in a *Show* group of its own, greyed in Relax mode, which has no
  such column.
- ⚙: on/off switches are marked ☑/☐ (*Session Monitor*, *Developer mode*), as *Open on
  start* already was; Layout's one-of-two keeps ✓.
- ⚙: developer mode's Update reads *Update to a commit ▸*, without the extra `…`.
- README: Columns, Versions (both languages).
- Versions: `v4.7.0`.
- Tagged `v4.7.0`.

## 2026-11-12 – v4.6.0: Relax mode's names on wooden signs

### Changed
- Relax mode: a session's name is on a small wooden sign in the task board's wood (#a87b4f,
  a dark edge, a light inner line, a soft shadow) with dark brown text, instead of white on
  a dark see-through box. An ended session's sign is weathered grey. The status under the
  name, shown when zoomed in, is dark brown; the ⚒ and ! badges keep their colours.
- README: Relax mode, Versions (both languages).
- Versions: `v4.6.0`.
- Tagged `v4.6.0`.

### Fixed
- Relax mode: a busy or waiting session's name was drawn in its badge's larger font, so it ran
  into the tool's dot in front of it.

### Known
- Seen on test pages by day, at night and zoomed out; the status line when zoomed in and the
  real AMC window are not seen yet.

## 2026-11-12 – v4.5.0: v4.4.2 released as 4.5.0

### Changed
- No change to the tools: v4.5.0 is v4.4.2 under a new version number. Together with
  v4.4.0 to v4.4.2 it brings developer mode, the Session Monitor column that can be hidden,
  picking several sessions in the session list, and no conhost leak on Windows.
- Versions: `v4.5.0`.
- Tagged `v4.5.0`.

## 2026-11-12 – v4.4.2: several sessions at once in the session list

### Added
- Session list: Ctrl+click adds or removes a session, Shift+click picks the range from the
  last one clicked. A right-click on one of those picked acts on all of them: *Copy N rows*
  and *Terminate N sessions* (one after another, without asking, as Terminate always did);
  Open on start, Fork and Model are for one session only. A plain click still picks one.
- README: Session list, Versions (both languages).
- Versions: `v4.4.2`.
- Tagged `v4.4.2`.

### Known
- Tried on a test page, not yet in the real AMC window.

## 2026-11-11 – v4.4.1: Session Monitor can be hidden, no conhost leak on Windows

### Changed
- The two sections below, as a version.
- README: Versions (both languages).
- Versions: `v4.4.1`.
- Tagged `v4.4.1`.

## 2026-11-11 – the Session Monitor column can be hidden

### Added
- ⚙ → *Session Monitor*, under Layout, hides or shows the Session Monitor column; the panes
  take its room. The choice is kept in this window, like the column widths, so the remote
  desktop keeps its own. Relax mode and full width (⇔) are not affected.
- README: Columns (both languages).

## 2026-11-11 – Windows: the Antigravity usage read leaves no console behind

### Fixed
- Windows: reading Antigravity's limits every 10 minutes left one `conhost.exe` behind
  each time, about 360 (1.9 GB) after 3.7 days. The hidden `agy` was only terminated, which
  leaves pywinpty's socket pair open, so its reader thread kept the pty and its console host.
  It is now closed (`close(force=True)`). Linux still terminates it, as ptyprocess's
  `close()` waits forever for the read in progress there.
- This is 486e60f again, on top of v4.4.0. Picking it in developer mode keeps developer
  mode; picking 486e60f itself goes back to before it.

### Known
- Run on Windows in developer mode (05a959b): no `conhost.exe` was left behind. That the
  Antigravity limits still refresh every 10 minutes there is not confirmed.

## 2026-11-11 – v4.4.0: developer mode, Update to any commit

### Added
- ⚙ → *Developer mode*, turned on only after a warning is agreed to and kept in this
  computer's `hud-config.json`. *Update* then lists the last 30 commits of GitHub's
  `master`, with tags marked and the current one dotted, and moves to the one picked,
  newer or older, after asking. It refuses when this copy has commits not on GitHub, is not
  on `master`, or would overwrite changes not committed (`git reset --keep`). Clicking it
  again turns it off.
- README: Developer mode, Versions (both languages).
- Versions: `v4.4.0`.
- Tagged `v4.4.0`.

### Changed
- The Windows fix for the Antigravity usage read (486e60f, closing the hidden `agy`) is
  reverted before this version, as it has not run on Windows yet. In developer mode a
  Windows computer can pick 486e60f to try it.

### Known
- Developer mode has not run in the real AMC window: it was tested in temporary git
  repositories and drawn on a test page.

## 2026-11-07 – v4.3.0: Relax mode's seasons and fireworks

### Added
- Relax mode: seasons, by this computer's calendar (spring from March, summer from June,
  autumn from September, winter from December). Spring: about half the round trees blossom
  pink, twice the wild flowers, fresher grass. Autumn: most trees orange, red or yellow
  (about a third of the pines stay green), golden grass, fewer flowers. Winter: snow on the
  trees, the round ones bare, duller grass, no flowers. Each tree keeps its colour (from
  where it stands); the recoloured pictures are made once and kept. The top left label shows
  the season.
- Relax mode: fireworks when the camp reaches a new era: rockets from below bursting over the
  camp for about 10 seconds, at 30 frames a second on a canvas of their own, and "🎆 Town →
  City 🎆" at the top. The era reached is kept per computer (`amc-relax-era`), so a restart
  does not set them off again, and the first time Relax mode is shown only notes it.
- README: Relax mode, seasons and fireworks (both languages).
- Versions: `v4.3.0`.
- Tagged `v4.3.0`.

### Known
- On a page opened from `file://` the trees keep their summer colours (the browser does not
  let the page read the pictures); Agent Mission Control loads them from its own server.

## 2026-11-07 – v4.2.1: Relax mode: many sessions no longer overlap

### Fixed
- Relax mode: with many sessions, a building could stand under the room kept for another
  one's skyscraper, so its name and click area were under the other's: on the 20-session
  test pages Session 18 and 19 were under Session 2, and one of 20 could not be
  double-clicked. Each session still keeps room for a skyscraper (2 building widths high);
  when that leaves any two on each other, the whole camp is laid out again keeping 1.4, then
  0.7. With few sessions nothing moves.
- Versions: `v4.2.1`.
- Tagged `v4.2.1`.

### Known
- With many sessions, a session that later grows into a tall tower may hide the one behind it.

## 2026-11-07 – v4.2: Relax mode's weather

### Added
- Relax mode: weather. Each half hour is cut in two at a random point 10 to 20 minutes in,
  and each part has its weather, unlike the one before: clear, cloudy, rain or fog, and from
  November to February snow (a winter's odds: clear 30%, cloudy 25%, snow 20%, fog 15%, rain
  10%; otherwise clear 40%, cloudy 27%, rain 20%, fog 13%). It comes from the clock, so every
  window shows the same. No network.
- Cloudy: a grey sky with 34 more clouds; rain: a dark sky full of grey cloud, the ground
  darker and wet, animals standing still; fog: white, thicker far off; snow: snow lying on
  the ground in drifts, the hills beyond the map white.
- Rain (650 drops) and snow (550 flakes) fall in the world, each to a point on the ground,
  so far ones are smaller and slower and zooming in brings them close; on a canvas of their
  own, 20 times a second, only while it rains or snows and the camp shows.
- A change of weather fades in over 3 minutes: the old picture under the new one, composed
  every 3 seconds, and the rain or snow thinning or thickening with it.
- The top left label shows the weather now.
- README: Relax mode, weather (both languages).
- Versions: `v4.2`.
- Tagged `v4.2`.

### Known
- A full 3-minute change has not been watched end to end; the fade was checked at 25% and
  60% on test pages.

## 2026-11-07 – v4.1.2: Relax mode: a city's windows at night, fences in front of animals

### Fixed
- Relax mode: a city's windows did not light at night; only a metropolis's and a megacity's
  did. New `tools/relax_lit.py` makes `med-*-lit.png` (20 pictures, 80 KB) from the
  medieval pictures: their dark glass, away from the roofs, seven panes in ten on. A city
  loads them with its pictures and lights them as a metropolis does.
- Relax mode: an animal in a paddock was drawn over its front fence, so it looked outside it.
  The front fences are now on a layer of their own, drawn again over each penned animal
  (only there, so a tree in front of a fence keeps its place).
- README: a city's lit windows, `relax_lit.py` (both languages).
- Versions: `v4.1.2`.
- Tagged `v4.1.2`.

### Known
- A few door edges in a city light up with the windows.

## 2026-11-07 – v4.1.1: Relax mode's animals and paddocks

### Added
- Relax mode: animals, from `animals.png` (Quaternius' *Ultimate Animated Animal Pack*,
  rendered by `relax_art.py`), with the people's 5 Hz step and redraw. A tribe has deer,
  stags, foxes and a wolf; a village and a town two cows and a bull in one paddock, two
  horses, a donkey and an alpaca in another, and deer, a stag, a fox and a wolf loose; a city
  three horses and a donkey in a paddock outside its wall, dogs, a deer, a stag and a fox; a
  metropolis and a megacity dogs, a deer and a fox. Tame ones loose live near the buildings,
  wild ones anywhere on the grass. They graze, wander round their home (dogs, foxes and
  wolves faster and further) and stand; at night (20:00 to 5:30) they keep still.
- Relax mode: paddocks, a rectangle of fence square to the map (360 by 168, a city's 270 by
  126), drawn as posts and rails after the perspective warp so they narrow away from the
  camera; never on a road, the river, a building or another paddock, and nothing grows in
  them. The view, zoomed all the way out, takes them in too.
- Relax mode: the people and the animals cast the shadow of their own outline, as the
  buildings do.

### Changed
- Relax mode: a village's and a town's loose fences are gone; fences are only round paddocks.
- README: Relax mode, animals (both languages).
- Versions: `v4.1.1`.
- Tagged `v4.1.1`.

### Known
- An animal is drawn over the front fence of its paddock, as the people are over buildings.
- CPU on the WebKit test pages, with the animals: a town about 5.7% of one core (as before),
  a megacity about 5.9%; WebKit memory about 16 MB more (the animals' shadow outline).

## 2026-11-06 – v4.1: Relax mode in perspective, sessions as trades with yards

### Changed
- Relax mode: the camp is seen in perspective. The world is drawn flat with a margin round
  the map, then the ground is warped row by row: its far side (the top) is drawn at 55% of
  the width of the near side and 75% of the height. Buildings, lamps and trees are stood up
  after the warp, straight, sized for where they stand. Names, people, fires, the night's
  lights, a metropolis's lit windows and clicks follow the same warp.
- Relax mode: roads, the river and bridges are stroked with a pen squashed like the ground,
  so a road across the screen is thinner than one up it.
- Relax mode: the far ground is hazier and the near ground a little darker; every building,
  yard, lamp, tree and rock casts the shadow of its own outline to the right (a tower's long,
  a wreck's short).
- Relax mode: zoomed all the way out, the view frames the buildings (and the mountains above
  them) instead of the whole map, so the empty corners the tilt leaves stay out of it.
- Relax mode: hills, scattered woods and rocks beyond the map's sides, and a fringe of trees
  along them inside it. The mountains are twice as high, to stand above the far side.
- Relax mode: from a village on, a session's house (50 messages) or tower (200) may be a
  trade instead, fixed per session: shop, smithy, tavern, sawmill or warehouse; church, town
  hall or windmill; in a metropolis a café, a mall or other towers. Each session's building
  has a yard of one or two smaller ones behind it (a farm, stall, shed, fountain…).
- README: Relax mode (both languages).
- Versions: `v4.1`.
- Tagged `v4.1`.

### Known
- Redrawing (only when a building, status or the time of day changes) takes about 150–450 ms
  on the test pages, up from 70–270 ms; dragging and zooming do not redraw. The flat canvas
  with its margin is about 4980×2415 pixels at 1.5× screens. Not yet measured in the real
  window.

## 2026-11-06 – v4.0.2: Relax mode's landscape: mountain ranges, sky, woods and ponds

### Changed
- Relax mode: the mountains are two continuous ranges instead of a row of separate peaks: a
  pale far range and a green near one, their ridge line smooth noise so no two stretches
  look alike, lit from the left with a shaded face down from every top, and snow on the
  tops. Both ranges fill down to the ground, so no sky shows under them.
- Relax mode: a sky with clouds behind the mountains, hazier over a metropolis; wooded
  foothills with pines in front of them; the river comes out from under the foothills.
- Relax mode: the grass has patches, tufts and drifts of wild flowers; ponds, woods, single
  trees and rocks where there is room. All of these are many in a tribe and fewer as the
  camp grows into a city.
- Versions: `v4.0.2`.
- Tagged `v4.0.2`.

## 2026-11-06 – v4.0.1: Relax mode's buildings face the road, street lights by era

### Fixed
- Relax mode: the bar beside the camp did not resize it. Relax mode hides the two columns the
  bar measured, so the camp shrank to its least width at the first drag and stayed there.
- Relax mode: every building faced the same way. Each now has its door towards the road
  beside it, drawn mirrored where the road is on its right; a session's person and a
  village's or town's road to the door follow it. A mirrored picture is lit from the right.
- Relax mode: street lights start in a city. A tribe, a village and a town have none, so a
  town is darker at night than before. A city has its lanterns, a metropolis and a megacity
  modern lamps (`lamp.png`, `lamp-double.png`, made by `relax_art.py`) with their arms over
  the road, two arms on an avenue.
- README: Relax mode, CPU in the full window (both languages).
- Versions: `v4.0.1`.
- Tagged `v4.0.1`.

### Known
- CPU in the full window, measured at a town (547 messages, dusk, 2026-11-05): Relax mode
  about 9.1% of one core, Office mode 9.05%. The biggest era is still measured only on a test
  page.

## 2026-11-05 – v4.0: Relax mode's new camp, from a tribe to a megacity

### Changed
- Relax mode's sections below, together: terrain, a fixed map with wheel zoom, six eras,
  buildings under construction, and the camp showing after dark.
- README: the CPU figure of Relax mode, which was unverified, is replaced by what was
  measured.
- Versions: `v4.0`.
- Tagged `v4.0`.

### Known
- Published before the full test. CPU is measured only on a test page without terminals:
  about 5% of one core at 12000 messages, day and night. The limit of 10% is not confirmed in
  the full window.
- Animals and traffic are not in this version; they move to 4.x. `web/relax/animals.png` is
  in the repo but not used yet.
- With 20 sessions, one can be hard to double-click at fit zoom, as a tower stands in front
  of it; zooming in works. Double-clicking a discussion in the camp is not verified. A city's
  windows do not light at night; a metropolis' and a megacity's do.

## 2026-11-05 – Relax mode: the camp shows after dark

### Fixed
- Relax mode: from dusk to dawn the camp was hidden under one solid colour. WebKitGTK showed
  the night canvas's `mix-blend-mode: multiply` as an ordinary opaque canvas. The dark is now
  a see-through colour with the lights cut out of it, so it needs no blending. It also covers
  the strip around a map that does not fill the window.

## 2026-11-05 – Relax mode: six eras, a camp that fills up, old and new side by side

### Added
- Relax mode: a sixth era, the megacity, at 10000 messages. The eras now start at 0, 100, 500,
  1000, 5000 and 10000.
- Relax mode: a city's buildings are from Quaternius' Medieval Village MegaKit, with windows,
  doors and a room behind them added, and roofs recoloured so that only sessions' are red or
  teal. The earlier Kenney buildings are a village's and a town's.

### Changed
- Relax mode: buildings that are nobody's come one by one: one per 100 messages up to 1000,
  then one per 500. At each new era a random half of those standing go up one style.
  A session's building always takes on the new era's.
- Relax mode: a session's building is drawn at 1.2 times its size, the others at 0.8.
- Relax mode: everyone keeps their place from era to era. Existing sessions move once, with
  this change.
- Relax mode: pictures only a city and a metropolis use load when the camp reaches them.
- README: Relax mode (both languages).

## 2026-11-05 – Relax mode: a fixed map, a real city, and a metropolis

### Added
- Relax mode: a fifth era, the metropolis, from 5000 messages: asphalt, towers, a mall, parks
  and car parks, no wall. A session's building follows it: a stall, a shop, flats, an office,
  a skyscraper, with teal or red roofs, and a cleared site when it has ended.
- Relax mode: the wheel zooms around the pointer and dragging moves the map. Names are drawn
  at one size on a canvas of their own.
- Relax mode: a city has a plaza, avenues, a road along each bank and side streets that branch
  off them, with bridges only on the avenues. It has shops, a tavern, a smithy, a sawmill,
  warehouses, a church, a town hall, farms, windmills, a watermill and 14 kinds of house, each
  where it belongs.
- A busy session's building is under construction.
- Relax mode: a metropolis's windows light up at night, on a canvas of their own over the
  dark, and a discussion there is a fire pit with benches and parasols.
- `relax_art.py`: make only the pictures named on its command line. The pictures now also use
  Kenney's City Kit (Commercial) and Car Kit, and `animals.png` from Quaternius' Ultimate
  Animated Animal Pack (all CC0), made but not yet shown.

### Changed
- Relax mode: the map is one size, 1800 x 1350, in every window, rather than growing with
  the sessions. Buildings no longer move when the window does.
- Relax mode: more street lights in a town, a city and a metropolis, and more buildings in a
  metropolis's outskirts.
- README: Relax mode (both languages).
## 2026-11-05 – v3.5.18: a popup after Update lists what it brought

### Added
- After *Update*'s restart, a popup lists the titles of the `CHANGELOG.md` sections this
  update brought, once: they are kept in `Session HUD/update-note.json` (not in git), which
  goes as it is read. OK or Esc closes it. A copy on older code writes no list, so its update
  to this version shows no popup; the next one does.
- README: Update, Versions (both languages).
- Versions: `v3.5.18`.
- Tagged `v3.5.18`.

## 2026-11-05 – v3.5.17: Update goes to tagged versions only

### Changed
- ⚙ → *Update* moves forward to the newest version tag on GitHub's `master` instead of
  `git pull`, so commits after that tag, which may still have bugs, are not taken. A copy
  already past the tag stays where it is. A folder that is not a clone becomes one at that
  tag. A tag moved after a fix is followed. A copy still on older code pulls `master` one
  last time when it updates to this version.
- README: Update, Versions (both languages).
- Versions: `v3.5.17`.
- Tagged `v3.5.17`.

## 2026-11-05 – web links in terminals open

### Fixed
- An `http://` or `https://` address in a terminal was plain text, so a click did nothing. It
  is now a link, also when it goes on in the next row, and opens in the default browser of the
  computer you are at: `Api.open_url` in the AMC window (http and https only), the browser's
  own on the remote desktop, which cannot call `open_url`.
- A link a program marks itself (OSC 8) did nothing in the AMC window. It opens the same way.
- On the phone, an address in a *Chat* message is a link to the phone's browser. The *Term*
  view has no links.
- README: Phone page, Remote desktop (both languages).

## 2026-11-05 – paths with spaces in links

### Fixed
- A full path with spaces and no backticks was cut at the first space, in terminals and in
  the phone's *Chat*. The next words (at most 6) are now tried too, longest first, and the
  link reaches the last word that looks like more of a path. A path the AI broke onto the
  next line at a space is tried with the space as well.
- README: Remote desktop (both languages).

## 2026-11-05 – paths in terminals open their files

### Added
- A full path in a terminal of the AMC window is a link: a click opens the file with its
  default app (`Api.open_path`). A program or a script opens its folder instead. The remote
  desktop's click still downloads; it cannot call `open_path`.
- README: Remote desktop (both languages).

## 2026-11-05 – Cross-check: follow-ups show what was asked

### Fixed
- A Cross-check follow-up went to the participants but was not kept, so its tab showed only
  the answers. It is now saved (`followUps` in the discussion's file) and shown under its
  `Follow-up N` heading. Follow-ups asked before this have no text to show.
- README: Cross-check (both languages).

## 2026-11-05 – Relax mode: the board does what the Tasks column does, day and night

### Added
- Relax mode's board: a click on a task's date opens the calendar, *History* shows the
  finished and discarded tasks with a restore on their status, and a box writes to Task
  Reminder, so nothing of the Tasks column needs Office mode.
- Relax mode: day and night by this computer's clock. A colour multiplied over the camp (a
  canvas of its own, drawn again only as the hour moves on, none at all by day), pale around
  the lit buildings and the lanterns; names, badges and the era's label stay bright.

### Fixed
- Relax mode: the board's height moved with its list, and the camp's layout with it, so a
  task added or History shown moved the buildings. The board has a fixed height now.
- README: Relax mode (both languages).

## 2026-11-05 – Relax mode: from a tribe to a city

### Added
- Relax mode: the whole camp grows with the messages of all the `agents.json` sessions,
  ended ones included: a tribe from 0, a village from 100 (dirt paths, a signpost, fences),
  a town from 500 (stone roads, lanterns, a fountain, stalls), a city from 1500 (wide brick
  roads, street trees, a wall). The top left of the camp shows what it is now and when the
  next one comes.
- Roads wind, end in front of a building's door, and go round buildings and props; trees
  keep off them.
- New pictures from Kenney's kits: fence, signpost, lantern, stalls, fountain, street tree.

### Changed
- Relax mode: names and status badges are drawn over everything, so a building no longer
  hides the name of the one behind it.

### Fixed
- An edited `relax.js` did not load: the browser cache kept the old one, since only the
  page's URL had a version. It now has one too, from the newer of the two files.
- `relax_art.py` uses its own port, so it no longer loads a running AMC's page.
- README: Relax mode (both languages).

## 2026-11-03 – v3.5.16: the remote desktop's 📎 in the tab bar's colors

### Changed
- Remote desktop: *📎* is drawn as a line icon in the tab bar's color (it follows the theme
  and lights up under the mouse like `+ ⇔ ⚙`); the emoji kept its own grey colors.
- Versions: `v3.5.16`.
- Tagged `v3.5.16`.

## 2026-11-03 – remote desktop: 📎 upload, paths broken across lines

### Added
- Remote desktop: *📎* left of `+` uploads files picked from that computer to the active
  tab, the same way as a drop. A Vivaldi app window did nothing on a drop.
- Remote desktop: files can be dropped anywhere on the page (over a pane: that tab,
  elsewhere: the active tab).

### Fixed
- Remote desktop: a path the AI broke onto the next line itself (Claude Code does at about
  the width) was cut at the break, so its download said "no such file". A row that ends at
  the right edge now goes on in the next one, after its indent; the file is tried whole,
  then up to each break, in case the next line was words.
- README: Remote desktop (both languages).

## 2026-11-03 – getting files back on the phone and the remote desktop

### Added
- `/api/download?path=<full path>` (phone page and remote desktop, with the token): any
  file of the computer, up to 500 MB, sent 1 MB at a time.
- Phone page: full paths in *Chat* messages are links that download the file; *⬇* next
  to 📎 takes a path typed in. Progress under the screen, what went wrong in a box.
- Remote desktop: full paths in a terminal are links (wrapped rows and wide characters
  before them included) that download the file; progress at the bottom right.
- README: Phone, Remote desktop (both languages).

## 2026-11-03 – v3.5.15: files dropped on the remote desktop, uploads up to 500 MB

### Added
- Remote desktop: files dropped on a terminal are uploaded to the computer running AMC
  (`/api/upload`, as the phone's 📎) and their paths there typed into that pane, quoted for
  that computer's shell. Before, the browser's own paths were typed, which that computer
  cannot read. Progress shows at the bottom right.

### Changed
- Uploads (phone 📎 and remote desktop) go up to 500 MB, from 20 MB, and are written to
  disk 1 MB at a time instead of held in memory; one cut short is removed.
- README: Phone, Remote desktop (both languages); Versions: `v3.5.15`.
- Tagged `v3.5.15`.

## 2026-11-03 – v3.5.14: the remote desktop's terminals take its size when used

### Changed
- Remote desktop: the smaller font for a terminal larger than its pane (just below) made
  the text too small. Instead the terminals' size is set by the window used last: a click or
  a key in the browser gives the shown terminals the browser's pane size (and resizing the
  browser follows while it is in use), a click or a key in the window on the computer takes
  them back. The font stays 14. `Api.resize` passes on only a change of size.
- README: Remote desktop (both languages); Versions: `v3.5.14`.
- Tagged `v3.5.14`.

## 2026-11-03 – the remote desktop's terminals fit its window

### Fixed
- Remote desktop: a terminal larger than its pane in the browser lost its bottom rows, with
  the message box of Claude Code and Codex, and its right edge. It now gets a smaller font
  (down to 6) until all of it shows, and 14 again when it fits. The terminals keep their size.
- README: Remote desktop (both languages).

## 2026-11-02 – v3.5.13: Accounts as a second-layer list

### Changed
- ⚙ → *Accounts ▸* is its own list with a way back, like *Theme ▸* and *Default AI ▸*. The
  accounts are read when it opens, so ⚙ no longer asks each tool for its account.
- README: Settings (both languages); Versions: `v3.5.13`.
- Tagged `v3.5.13`.

## 2026-11-02 – v3.5.12: tasks and new sessions on the phone, ⚙ → Restart

### Added
- Phone page, *Tasks*: the desktop's task list. A task's due date and status change where
  they show (*Finished* and *Discard* ask for the result or reason), *History* has the
  finished and discarded tasks with *Restore*, and a box writes to Task Reminder. The
  desktop's list updates at once (`/api/tasks`, `/api/task-history`, `/api/task-status`,
  `/api/task-due`, `/api/task-restore`, `/api/task-send`).
- Phone page, *+*: a new session with an AI tool installed on the computer, the Default AI
  first; a name already there asks before replacing (`/api/tools`, `/api/new`).
- ⚙ → *Restart*, above *Update*: asks, then restarts AMC the way *Update* does.
- README: Phone, Settings (both languages); Versions: `v3.5.12`.
- Tagged `v3.5.12`.

## 2026-11-02 – v3.5.11: the remote links as QR codes

### Added
- ⚙ → *Remote Access AMC ▸*: *▦ Show as QR code* under the phone link and the remote desktop
  link shows that link as a QR code below them, black on white in any theme, to scan with
  the phone's camera; the same row again hides it. Drawn by `web/vendor/qrcode.js`
  (qrcode-generator 1.4.4, Kazuhiko Arase, MIT), so it works offline.
- README: Remote access (both languages); Versions: `v3.5.11`.
- Tagged `v3.5.11`.

## 2026-11-01 – Send feedback goes to GitHub Issues

### Changed
- ⚙ → *Send feedback…* opens a new GitHub issue in the default browser instead of an email,
  so the author's email address is no longer in the code.
- README: Settings (both languages).

## 2026-11-01 – v3.5.10: no Claude usage without Claude Code

### Changed
- Without Claude Code installed, the usage panel has no CLAUDE section (5H BLOCK, TODAY/WEEK,
  MODELS, the pies) and does not wait on "USAGE scanning..." for it; the phone's usage
  leaves Claude out too. With no section at all it says so.
- README: Settings (both languages); Versions: `v3.5.10`.
- Tagged `v3.5.10`.

## 2026-11-01 – v3.5.9: pinning to the taskbar on Windows

### Fixed
- A taskbar pin of Agent Mission Control showed python's icon and ran pythonw.exe: Windows
  pins the process unless the window says otherwise. The window's property store now gets
  System.AppUserModel.RelaunchCommand (the launcher, `launch-agents.ps1`, hidden),
  RelaunchIconResource (`mission-control.ico`), RelaunchDisplayNameResource and the same
  AppUserModel ID as the process. A failure is logged (`amc-web.log`). An old pin has to be
  unpinned and pinned again.
- README: Setup step 4 (both languages); Versions: `v3.5.9`.
- Tagged `v3.5.9`.

## 2026-11-01 – v3.5.8: the phone's Chat button on Antigravity

### Fixed
- On the phone page an Antigravity session's *Chat* button was disabled with no sign of
  why, so pressing it did nothing. It is now greyed but pressable, and says "Antigravity
  has no Chat view (its conversations cannot be read): Term only".
- Versions: `v3.5.8`.
- Tagged `v3.5.8`.

## 2026-11-01 – v3.5.7: New token, and a warning

### Added
- ⚙ → *Remote Access AMC ▸* warns under the links: anyone with one who can reach your
  Tailscale network can control this computer through its AI sessions.
- *New token…* there (after asking): a new token in `hud-config.json`, in force at once.
  The servers now read the token from the "remote" settings on every request, so the old
  links get 403 without a restart.
- README: Phone (both languages); Versions: `v3.5.7`.
- Tagged `v3.5.7`.

## 2026-11-01 – v3.5.6: deleting Cross-checks

### Added
- `+` → *History*: a `✕` by each Cross-check deletes its file in `Session HUD/discussions/`
  for good, after asking (its question, answers and conclusion live only there); its `⚖`
  tab closes too. A running one cannot be deleted.
- README: Cross-check (both languages); Versions: `v3.5.6`.
- Tagged `v3.5.6`.

## 2026-11-01 – v3.5.5: same-name sessions, deleting closed ones

### Added
- `+` → *History*: a `✕` by each closed session deletes it from `agents.json` (and its pins)
  after asking; its conversation stays in its tool's history.

### Changed
- A new session or fork with a name already in `agents.json` no longer just fails: it says
  the old one will be replaced and offers *Replace it*, which puts the new entry in the old
  one's place (its tab closed, its pins dropped). A fork cannot take its source's name.
- README: Tabs (both languages); Versions: `v3.5.5`.
- Tagged `v3.5.5`.

## 2026-11-01 – v3.5.4: Update restarts on Windows

### Fixed
- ⚙ → *Update* on Windows said "restarting…" but did not restart: the launcher was started
  as PowerShell with `DETACHED_PROCESS` (no console), which likely ended at once. Now a
  helper with a hidden console of its own (out of the window's job when allowed) waits for
  this process to end, then runs the launcher; the window closes itself as its close button
  does. Linux the same, with `sh`. Both steps are logged (`amc-web.log`).
- Versions: `v3.5.4`.
- Tagged `v3.5.4`.

## 2026-11-01 – v3.5.3: Agy in Accounts, pasting screenshots on Linux, the version in ⚙

### Added
- ⚙ → Accounts lists *Agy · Switch…*: an `Agy login` tab running `agy` that types
  `/logout` once it is up (agy logs in and out only inside itself); `/login` is typed
  there, and quitting agy closes the tab. No account is shown: agy has no command for it.
- The foot of ⚙ shows the version, `git describe --tags --long` (`v3.5.3-0-g<commit>`), or
  without git the newest version in CHANGELOG.md.

### Fixed
- A screenshot tool that puts only a file link on the clipboard (`file://…`, no image)
  pasted nothing: it is read as an image, otherwise that file's path is typed.
- On Linux, when GTK finds no image on the clipboard, `wl-paste` (Wayland) or `xclip` (X11)
  are asked; a paste that still finds none logs the session type, what the clipboard
  offered and which tools are there to stderr (`amc-web.log`).
- README: Accounts, Images (both languages); Versions: `v3.5.3`.
- Tagged `v3.5.3`.

## 2026-11-01 – v3.5.2: Remote Access AMC, a shorter ⚙ menu

### Added
- ⚙ → *Remote Access AMC ▸*: the steps in order, each ticked when done or a button for it:
  *Install Tailscale* (a tab: `tailscale.com/install.sh` then `sudo tailscale up` on Linux,
  `tailscale-setup-latest.exe` on Windows), *Log in to Tailscale* (a `tailscale up` tab),
  *Turn on remote access* (a new token and `"desktopPort": 8771` in `hud-config.json` when
  there is none, served without a restart); then the phone (8770) and remote desktop (8771)
  links with the token, copied on click. *Check again* reads it all again.

### Changed
- ⚙ → *Theme ▸* and *Default AI ▸* are second-layer lists (with *◂ Back*); the first layer
  shows the current one ("Theme: Classic ▸"). The menu went from 22 lines to 10.
- `+` → *New Antigravity session…* is now *New Agy session…*.
- README: Phone, Theme, Default AI, Antigravity tabs (both languages); Versions: `v3.5.2`.
- Tagged `v3.5.2`.

## 2026-11-01 – v3.5.1: Update restarts, non-clone folders, installing on Windows

### Changed
- ⚙ → *Update from GitHub* is now *Update*. It asks first, and after pulling a new version
  restarts Agent Mission Control through its launcher (`launch-agents.ps1` /
  `launch-agents.py`, which close the old window as its close button does); already up to
  date or an error, it stays.
- `+` → *Download and install it* keeps the menu open while it starts and shows why it
  could not start there (in red); a tab that ended at once says so. *Switch…* (Accounts)
  shows its error too. Both failed silently before.
- An install or login tab's last output, how long it ran and, when it could not start, its
  command go to stderr (`Session HUD/amc-web.log` on Windows).

### Fixed
- *Update* said "this folder is not a git clone" for a downloaded zip or a copied folder.
  It now makes it one: `git init`, `origin` =
  `https://github.com/Qertile/Agent-Mission-Control.git`, fetch `master`, a tools file that
  differs from GitHub's copied to `.update-backup/<time>/` (`.gitignore`d) and then replaced;
  your own `.gitignore`d files are left alone. Git is installed first when missing.
- `+` → *Download and install it* on Windows only printed `irm … | iex` (cmd.exe turned the
  inner quotes of `-Command "…"` into `\"`), and with `-EncodedCommand` said "access denied".
  The tab now runs `powershell.exe -File <temp>\amc-install-<tool>.ps1` itself (no cmd.exe),
  whose first line runs `irm <url>.ps1 | iex` in a PowerShell of its own, so the installers'
  `exit` does not close the tab before *Press Enter to close*.
- README: Update, Installing a tool (both languages); Versions: `v3.5.1`.
- Tagged `v3.5.1` (an earlier `v3.5.1` and `v3.5.2` were withdrawn).

## 2026-10-31 – v3.5: move Task Reminder and Session Manager to the Default AI

### Added
- ⚙ → *Default AI* asks when `Task Reminder` / `Session Manager` are on another tool
  (and says which one is working and would be stopped): *Move them to …* replaces each
  entry in place (new id, the new tool, no model) and restarts an open one; *Only for new
  ones* changes the setting only.
- The move writes the old conversation's last 50 messages (Claude or Codex; not
  Antigravity) to `Agents Launcher/handoff/<name>.md` (`.gitignore`d), and the new tab's
  first prompt asks it to read that first. Tested with a real Codex tab: it read the file,
  then `CLAUDE.md`, and answered "Task Reminder 就緒".

### Fixed
- The phone's chat view (and the handoff) read Codex 0.16x rollouts, which have
  `item_completed` UserMessage / AgentMessage events instead of `user_message` /
  `agent_message`; Codex chats were empty before.
- README: Default AI (both languages); Versions: `v3.5`.
- Tagged `v3.5`.

## 2026-10-31 – v3.4: install a missing AI tool from +

### Added
- `+` marks a tool that is not installed as *New … session… (install)*; clicking it offers
  *Download and install it*, which opens an `Install …` tab (not in `agents.json`) running
  the maker's own installer: `claude.ai/install`, `chatgpt.com/codex/install`,
  `antigravity.google/cli/install` (`.sh` with curl, or wget, on Linux; `.ps1` through
  `irm | iex` on Windows). Enter closes it.
- After such a tab, and the Accounts login tabs, Agent Mission Control adds to its own PATH
  what the installer added (Windows' saved PATH, and `~/.local/bin`), so the new tool works
  without a restart.
- README: Installing a tool (both languages); Versions: `v3.4`.
- Tagged `v3.4`.

## 2026-10-31 – v3.3: switch AI accounts

### Added
- ⚙ → *Accounts*: the account each installed tool is logged in with (Claude's email from
  `claude auth status --json`, Codex's `codex login status`), filled in after the menu
  opens. *Switch…* opens a temporary `Claude login` / `Codex login` tab (not in
  `agents.json`) running `claude auth logout` + `claude auth login` or `codex logout` +
  `codex login`, which closes on Enter. Antigravity has no login command, so it is not listed.

### Changed
- A tab gone from the tab list (a finished login tab, a session removed from
  `agents.json`) is now taken off the tab bar.
- README: Accounts (both languages); Versions: `v3.3`.
- Tagged `v3.3`.

## 2026-10-31 – v3.2: Default AI, Update installs git

### Added
- ⚙ → *Default AI*: Claude, Codex or Antigravity (installed ones only) for `Task Reminder`
  and `Session Manager`, made on their first send; kept as `"defaultTool"` in
  `hud-config.json`. Existing tabs keep their tool. With none picked, or the picked one
  not installed: Claude Code, otherwise Codex, otherwise Antigravity.

### Changed
- ⚙ → *Update from GitHub* installs git when there is none: on Windows the latest MinGit
  from Git for Windows' GitHub releases (64-bit or ARM64) into
  `%LOCALAPPDATA%\Programs\MinGit`, no admin, used by Agent Mission Control only (not
  added to PATH); on Linux `pkexec apt-get install -y git`.
- README: Default AI, Chat box, Update from GitHub (both languages); Versions: `v3.2`.
- Tagged `v3.2`.

## 2026-10-31 – v3.1: Codex fork, no-Claude PCs, Update and Feedback

### Added
- Forking a Codex session: right-click → *Fork…* or `+` → *Fork session…* adds a
  `"tool": "codex"` session with `"fork_of": "<thread>"` and starts it with
  `codex fork <thread>` (its model too); the new thread is found as a new Codex tab's.
  Antigravity has no fork, so *Fork…* stays grey on its sessions.
- ⚙ → *Update from GitHub*: `git pull --ff-only` in this folder, the result under it
  ("Already up to date", "Updated: restart …", or git's error); needs git and a clone.
- ⚙ → *Send feedback…*: a new email to the author, titled "AMC Feedback", in the default
  mail app (on the remote desktop page, that computer's).

### Changed
- `Task Reminder` and `Session Manager`, made on their first send, are Claude tabs when
  Claude Code is installed, otherwise Codex, otherwise Antigravity.
- `+` → *New session…* is now *New Claude session…*; every new session's name box says
  "Session Name".
- README: Fork, Update from GitHub, Send feedback, Chat box (both languages); Versions: `v3.1`.
- Tagged `v3.1`.

## 2026-10-31 – v3.0: installing on a new PC

### Changed
- `install.ps1` (Windows) offers to install each missing item instead of only listing
  it, just for this user, no admin needed: Claude Code (Anthropic's installer, its
  `.local\bin` added to PATH), Python 3.12.10 from python.org (x64 or ARM64, before the
  Store stub on PATH, then the pip modules in the same run), the NuGet provider before
  ImportExcel, and DejaVu Sans Mono 2.37 from GitHub into the user's fonts.
- `install.sh` (Linux) offers one `sudo apt install` for the missing packages (with
  `curl` when Claude Code is missing), then Claude Code with Anthropic's installer.
- Claude Code, Codex and Antigravity are each optional in both installers (`OPTIONAL`);
  only having none of the three counts as missing. Without Claude Code, a new
  `agents.json` starts with no tabs instead of a Claude tab that cannot start.
- `+` → *New session…* says "claude is not on PATH" when it is missing, like Codex and
  agy, instead of adding a tab that cannot start.
- README: Requirements, Setup and Linux (both languages); Versions: `v3.0`.
- Tagged `v3.0`.

## 2026-10-31 – v2.7: Relax mode

### Added
- **Relax mode** (⚙ → *Layout* → *Relax*, kept per computer): the Tasks and Sessions
  columns become a camp seen from above (`web/relax.js`), merged from the `relax-mode`
  branch.
  - A building per session, scattered, growing with the messages typed into it
    (transcripts read as they grow; Antigravity: 6 per hour open): campfire 0, tent 1,
    cabin 10, house 50, tower 200. An ended session is a wreck, its name dark grey.
  - Its person by status: busy works, waiting waves, idle sits and strolls every 20–40 s.
  - Cross-check discussions as a campfire with the models on logs, the answering one
    standing, flames while a step runs.
  - A sticky top bar: the open tasks on a board (status click opens the status menu) and
    stamina bars (each tool's limits left).
  - Hover for name, status and messages; double-click shows the tab, starts an ended
    session or opens a discussion; right-click is the session menu.
  - Drawn only when it changes, people on a 5 Hz timer redrawing only their squares:
    about 7% of one core against Office's 4%, +17 MB; nothing while hidden or in Office.
  - Pictures: Kenney's Survival Kit and Fantasy Town Kit (CC0), made once by
    `tools/relax_art.py` + `relax_art.html` (not used at run time).
- The session rows carry `turns` (messages typed) and the tab list each tab's `tool`.
- README: *Relax mode* (both languages); Versions: `v2.7`.
- Tagged `v2.7`.

## 2026-10-31 – v2.6.1: fork a session

### Added
- **Fork** a Claude session: right-click it → *Fork…*, or `+` → *Fork session…* with any
  Claude session id, then a name. The new `agents.json` entry has `"fork_of"` and its
  first start runs `claude --resume <source> --fork-session --session-id <new id>`, so it
  goes on from the source's conversation under its own id; the source is untouched.

### Fixed
- **Clicking in a Claude or Codex tab puts the typing there again.** v2.6's drag-select
  took the left button from xterm.js, which then did not focus the terminal: typing only
  went in after clicking right at the cursor.
- README: *Working in the window*, *Fork* (both languages); Versions: `v2.6.1`.
- Tagged `v2.6.1`.

## 2026-10-30 – v2.6: pinned messages

### Added
- **Pins, each session its own, the same on the desktop, the remote desktop and the
  phone** (`pins.json` next to `agents.json`, not committed). Desktop: right-click
  selected text → *📌 Pin* or *Copy*; a pane with pins has a `📌 n · <latest>` line on
  top, opening into the list with `×` to unpin. Phone: tap a message in *Chat* →
  *📌 Pin*; the same line above the chat.

### Changed
- **Dragging selects text in Claude and Codex tabs** too. Both take the mouse, so a drag
  went to them and right-click made Codex paste; now the left button is handed to the
  terminal as Shift+button (which xterm.js keeps for selecting), and while text is
  selected neither a right-click nor the pointer moving reaches them. The wheel still does.

### Fixed
- **Remote desktop in a browser that keeps nothing** (private mode) asked for the token
  even when the link carried it.
- README: *Working in the window*, *Phone*, *Remote desktop* (both languages); Versions: `v2.6`.
- Tagged `v2.6`.

## 2026-10-30 – files and questions on the phone

### Added
- **📎 on the phone page:** photos and files (up to 20 MB each) are saved on this computer
  as `<temp>/amc-paste/phone-<time>-<name>` and their paths added to the message box.
- **Questions with options in the chat view:** Claude's AskUserQuestion shows as `❓` with
  numbered options and Other, the answer as `✅ …` (several answers joined by ` / `).
- **The question waiting for an answer** shows in a framed box at the bottom of the chat
  view, answered with the number keys. Claude Code writes a question to the transcript only
  once answered, so `ask_hook.py` (PreToolUse / PostToolUse hooks on AskUserQuestion in
  `~/.claude/settings.json`, set up by hand) keeps it in `<temp>/amc-ask/` meanwhile. A
  question whose answer or refusal is already in the transcript is not shown.
- README: *Phone* (both languages).

## 2026-10-30 – tables on the phone

### Fixed
- **Phone chat view: Markdown tables** were shown as their `|` lines, which wrapped into
  a mess on a narrow screen. They are tables now; a cell's text wraps inside it, and a
  table wider than the screen scrolls sideways on its own, not the page.
- README: *Phone* (both languages).

## 2026-10-30 – v2.5: remote desktop

### Added
- **The whole window in another computer's browser** (`"desktopPort"` in the `"remote"`
  block, e.g. 8771; Tailscale address and token as the phone page). `remote.py` serves
  `web/index.html` with `web/remote-desktop.js` in front, which turns the page's
  `window.pywebview.api` calls into requests and runs what the window here is told
  (`amc.syncTabs()` ...), plus each terminal's output. Private methods and pasting from
  this computer's clipboard cannot be called; files outside `web/` are not served.
- The terminals keep this computer's size there; dropping files is not available.
- `init()` runs once: a remote page opening does not start the sessions again.
- README: *Remote desktop* (both languages); Versions: `v2.5`.
- Tagged `v2.5`.

## 2026-10-30 – two word limits in Cross-check

### Changed
- **Cross-check has two word limits:** *reply* for the answers, revisions, reviews and
  follow-up answers (default 200, was 100 for everything), and *conclusion* for the
  summary and each follow-up's conclusion (default 500). Both are in the form and in
  *Settings…*, and on the tab's subtitle. A discussion from before keeps its one limit
  for both.
- README: *Cross-check* (both languages).

## 2026-10-30 – v2.4.1: Codex in Cross-check by default

### Changed
- **Cross-check ticks Codex by default** when it is installed, like Claude and
  Antigravity (it was left unticked). Its model stays Codex's own default.
- README: *Cross-check* (both languages); Versions: `v2.4.1`.
- Tagged `v2.4.1`.

## 2026-10-30 – right-click a tab

### Added
- **Right-clicking a tab** in the tab bar opens the session list's menu for that session
  (Copy, Copy all rows, Open on start, Terminate, Model; Settings… for a Cross-check).
  A closed tab has no row in the list, so only Copy all rows is enabled.
- README: *Session list* (both languages).

## 2026-10-30 – usage on the phone; no agy window on Windows

### Added
- **Phone page: usage**, a line per tool with each limit in percent used (Claude 5H and
  WEEK, Codex's windows, Antigravity's model groups), refreshed every 30 seconds.
- README: *Phone* (both languages).

### Fixed
- **Windows: a console window flashed every 10 minutes** while Agent Mission Control read
  `agy models`; that call now starts agy with no window, as Cross-check already did.

## 2026-10-30 – v2.4: thinking… on the phone

### Added
- **Chat view shows *thinking…*** at the bottom while the session is busy, pulsing like a
  busy tab's dot on the desktop; it goes when the session is idle. The chat API now
  returns the session's status.
- Tagged `v2.4`.

## 2026-10-30 – phone page

### Added
- **A page for the phone** (`Session HUD/remote.py`, `web/mobile.html`), off unless
  `hud-config.json` has `"remote": {"token": ...}`. It listens only on the Tailscale
  address, port 8770, and every API call needs the token (403 otherwise).
- The running sessions in a list, the closed ones under *History* (picking one opens it).
- *Chat* view: only the typed messages and the replies, read from the Claude transcript or
  the Codex rollout (no tool calls, no thinking). *Term* view: the tab's terminal at the
  desktop's size, from the last 400,000 characters of its output that the window now
  keeps. Antigravity has *Term* only.
- Keys `1 2 3 ↑ ↓ ⌫ Enter Esc ⇧Tab` and a message box that types into the session.
- README: *Phone* (both languages).

## 2026-10-30 – name: Agent Mission Control

### Changed
- **The project is called Agent Mission Control** everywhere instead of AI-Infra: README
  titles (and the link to the Chinese part), the setup comments, and the folder paths in
  `Task Manager/CLAUDE.md` and the README's schedule command, which now say
  `Agent-Mission-Control\...` because that is the folder a clone makes.

## 2026-10-30 – reorder sessions in the session list

### Added
- **Drag a session up or down the session list** to reorder it; a bar marks where it will
  go. The order is saved in `agents.json` (as dragging a tab does), so the tab bar follows.
  Only `agents.json` sessions move; discussions and sessions from other terminals don't.
- README: *Session list* (both languages).

## 2026-10-30 – status menu order

### Changed
- **Task status menu:** Pending / Ongoing / Checking, then a line, then Finished and
  Discard together (the two that ask for a result and take the task off the list).

## 2026-10-30 – a reason on Discard

### Added
- **Discard asks for the reason**, in the same box as Finished's result (Enter; empty =
  `discarded`; Esc cancels). It goes in as the result `discarded: <reason>` (where
  Finished's would), so the Excel file's Discarded rows carry it; restoring the task
  drops it and keeps the results from before.
- README: Status and Task history (both languages).

## 2026-10-30 – task results, task history, Discard, `+` History

### Added
- **Result on Finished:** picking Finished asks for the task's result (Enter; empty =
  `finished`; Esc or a click elsewhere cancels). It is written to `tasks.md` as
  `→ 結果 (YYYY-MM-DD)：…` under the task, or under each sub-item that has no result yet
  (results already there stay), so the sync puts it in the Excel Result column.
- **Task history:** a clock at the top right of the task list switches it to the finished
  tasks in `tasks.md` (latest first, with sub-items and results) and the Excel file's
  Discarded tasks. *Restore → Pending* on a task's status: a finished one is unticked and
  loses the result lines dated its finish day; a Discarded one is written back to
  `tasks.md` (dates, sub-items, results) and its Discarded rows leave the sheet.
- **Discard** in the task status menu: the task's rows become Discarded in the Excel file
  and it leaves `tasks.md`; the task history can restore it.

### Changed
- **`+` menu:** new sessions and Cross-check… only; the sessions not running and the past
  discussions (all of them now) moved into *History (n) ▸*, with *◂ Back*.
- README: Status, Task history, `+` → History (both languages).

## 2026-10-29 – paste images

### Added
- **Paste an image into a tab:** Ctrl+V / Ctrl+Shift+V with an image on the clipboard
  saves it as `<temp>/amc-paste/paste-<time>.png` and types the path into the tab (as a
  dropped file); Claude reads it on send. On Linux WebKitGTK gives the page no image, so
  it is read from the GTK clipboard; on Windows the page's paste event (not tested yet).
  This also covers Claude Code's own Ctrl+V image paste, which needs `xclip` / `wl-paste`
  on Linux.

### Changed
- **Ctrl+V** in a tab is the browser's paste (text or image), like Ctrl+Shift+V; it is no
  longer sent to the program as `^V`.
- README: *Images* under *Working in the window* (both languages).

## v2.3 – 2026-10-29

Tagged `v2.3`. Since `v2.2`: Cross-check (below).
- README: `v2.3` in the Versions table, *Cross-check* under *Working in the window* (both
  languages).

## 2026-10-29 – Cross-check

### Added
- **Cross-check** (`Session HUD/discuss.py`): `+` → *Cross-check…* asks Claude, Codex and
  Antigravity one question, each in print mode on a conversation of its own, resumed every
  turn. Modes *discuss* (all answer, then revise on the others' answers; the lead sums up)
  and *review* (the lead answers, the others review, the lead replies; the first reviewer
  sums up). Rounds 1–3, default 2; a word limit per reply, default 100. Models default to
  Sonnet and agy's medium Flash.
- **Discussion tab** (`⚖`): the rounds side by side; a follow-up goes to every participant
  and then one writes the conclusion. *Send to…* on a summary or conclusion pastes it into
  a running session's tab and submits it.
- **Session list:** open or running discussions show with `⚖` and the tokens of all their
  models. Right-click: Open on start, Terminate (kills the step under way, closes the tab),
  Settings… (name, models, lead, word limit; who takes part, the mode and the rounds stay).
- A conversation that cannot go on (agy has answered `INVALID_ARGUMENT`) is retried once on
  a new one, given the question and the latest summary or conclusion.
- Discussions are saved in `Session HUD/discussions/` (git-ignored).

### Not tested
- Codex as a participant (no codex on the test machine); Cross-check on Windows.

## v2.2 – 2026-10-29

Tagged `v2.2`. Since `v2.1` (the sections below, down to *taskbar icon*):
- Themes under `⚙`: Classic (the original colors, the default) and nine more.
- Antigravity (`agy`) tabs: *New Antigravity session…* in the `+` menu, resumed by
  conversation, model per session, busy / idle.
- The usage panel split per tool (CLAUDE, CODEX, ANTIGRAVITY), each with its pies and its
  weekly reset; agy's limits read from its `/usage`.
- A busy tab's status dot pulses; a session with no terminal is called a background job.
- The window's taskbar icon is the desktop shortcut's (Linux and Windows).
- `+`, `⇔` and `⚙` pinned at the right of the tab bar.
- README: `v2.2` in the Versions table (both languages).

## 2026-10-29 – tab bar buttons, limit lines, menu order

### Changed
- **`+`** moved from after the tabs to the right end of the tab bar, left of `⇔`, pinned
  there with `⇔` and `⚙` (24px like them).
- **Codex and Antigravity limits** look like Claude's: the label line shows `5% used`,
  the reset (`resets Thu 11-05 11:24 · 6d23h left`) is the small italic line under it.
- **Session list right-click menu:** Open on start and Terminate come before the Model
  list, which is now last.

## 2026-10-29 – Antigravity tabs, usage per tool

### Added
- **Antigravity (`agy`) tabs:** `+` → *New Antigravity session…* (`"tool": "agy"`). The
  conversation agy makes at the first message is found (new since the tab started, in the
  working folder, after the tab's latest Enter) and saved as `"conversation"`; later starts
  run `agy --conversation <id>`. Model per session from `agy models` (`--model`). Busy /
  idle from the conversation's last step (status 8 while a reply runs).
- **Usage per tool:** the usage panel has a CLAUDE, a CODEX and an ANTIGRAVITY section,
  each with its own pies. CLAUDE shows when the week resets; CODEX each window's reset with
  the time left. ANTIGRAVITY shows the weekly limit of each model group (GEMINI,
  CLAUDE/GPT), read from a hidden `agy` → `/usage` every 10 minutes.
- **Background jobs:** double-clicking a session with no terminal (a scheduled `claude -p`)
  says "<name> is a background job (no window)" instead of "runs outside this window"
  (Linux; `/proc/<pid>/stat`'s tty).

### Changed
- Time left over a day reads `6d5h`, not `149h12m`.

### Fixed
- An *Open on start* session whose tool is not installed (for example `codex`) stopped the
  window from starting any tab or showing usage. It now says "could not start" in its tab
  and the rest start.

## 2026-10-27 – busy tab dot pulses

### Changed
- A tab's status dot pulses while its session is busy, so busy and idle differ without the
  colors: in Nord the busy dot is the active tab's text color, and the Solarized themes' busy,
  waiting and idle colors are equally bright. Only the dot fades, so it stays apart from the
  tab's own background blink (finished or waiting, not on screen).

## 2026-10-27 – themes

### Added
- **Themes**, under the new `⚙` (settings) at the right of the tab bar: Classic (the original
  colors, the default), Dark, Light, Monokai, Solarized Dark, Solarized Light, Dracula, Nord,
  Gruvbox Dark and One Dark. A theme colors the page, the usage pies, the sparklines and the
  terminals (their 16 ANSI colors too), and is kept for the next start.

### Changed
- `⇔ full width` is now just `⇔` (its tooltip says what it does); `⇔` and `⚙` are 24px.
- Session status colors come from the theme (`amc_web.py` sends `var(--busy)` and the like).

## 2026-10-27 – taskbar icon

### Changed
- The window's taskbar icon is the desktop shortcut's (`Session HUD/mission-control.svg`)
  instead of python's. Linux: set before the window opens. Windows: set when it shows, and the
  window gets its own taskbar button instead of grouping under python (not yet tested on Windows).
- Windows desktop shortcut (`create-shortcut.ps1`) uses the same icon, from the new
  `Session HUD/mission-control.ico`, instead of a built-in Windows one.

## v2.1 – 2026-10-27

Tagged `v2.1`. Since `v2.0` (the sections below, down to *one window*):
- A model per session, picked from the session list's right-click menu.
- Codex tabs: *New Codex session…* in the `+` menu (stage 1).
- Panes as in VS Code: drag a tab onto a pane's edge to split it; the bars between panes
  resize them; tab order by dragging along the tab bar.
- Files dragged onto a pane type their full paths into that tab.
- Ctrl+Tab / Ctrl+Shift+Tab switch tabs; the tab bar has no scrollbar and the
  `⇔ full width` button stays on one line.
- README: `v2.1` in the Versions table (both languages).

## 2026-10-27 – drop files on a tab

### Added
- **Ctrl+Tab / Ctrl+Shift+Tab** switch to the next / previous running tab in tab bar
  order (wrapping around), from the terminals and the chat box alike; the tab is scrolled
  into view.
- **Tab bar without a scrollbar:** the bar is hidden; the mouse wheel over the tabs
  scrolls them sideways.
- **Files dragged onto the terminals:** dropping files from the file manager on a pane
  types their full paths into that pane's tab (quoted when they hold spaces or other
  special characters, followed by a space), as a terminal does. On Linux the page reads
  the `file://` addresses WebKitGTK puts in the drop (in its `text/html`, not its empty
  `text/uri-list`); on Windows, where the page only sees file names, `amc_web.py` takes
  the paths from pywebview's drop event. A path is typed once either way.

### Fixed
- **`⇔ full width`** wrapped to two lines when the tabs filled the bar. It stays on one
  line, pinned at the right end of the tab bar, and the tabs scroll under it.

## 2026-10-25 – panes as in VS Code

### Changed
- **Free pane layout in place of the two side-by-side panes:** drag a tab onto the
  terminal area; on a pane's left / right / top / bottom edge it gets a new pane there,
  on its middle it replaces that pane's tab (and leaves the pane it was in). Panes nest
  in any mix of rows and columns, in the three-column view as well as at full width. The
  bars between panes drag to resize (no pane below 120 px), `⊟` at a pane's top right
  closes it while its session keeps running, and a pane whose session ends closes. The
  layout and the focused tab are kept in the page's storage and come back at the next
  start without the sessions not running then. A tab restarting on a new model keeps its
  pane.
- **`⇔ full width`** (was *⇔ side by side*) now only hides the task and session columns.
- **Tabs easier to tell apart:** the tab typed into is lit with a bright underline, a tab
  shown in another pane has a dim underline; a pane's `⊟` is bigger.

### Added
- **Tab order by dragging:** drag a tab along the tab bar to move it; a bar marks the
  spot. The new order is written to `agents.json`, so it is kept and the session list
  follows it. The tabs now always stand in `agents.json` order (a session started from
  `+` used to go to the end).

## 2026-10-25 – Codex tabs (stage 1)

### Added
- **New Codex session… in the `+` menu:** adds a session with `"tool": "codex"` to
  `agents.json` and starts `codex` in its tab (with `prompts/<name>.md` as its first
  message when that file exists). Refused when `codex` is not on PATH.
- **Codex thread found by itself:** Codex chooses its session id and writes the rollout
  only at the first message, so Agent Mission Control takes the new rollout in the work
  folder whose thread started with the tab (by the latest Enter when two new tabs
  started together) and saves its id as `"thread"`. From then on the tab runs
  `codex resume <thread>`.
- **Codex in the session list:** this window's Codex tabs are listed with the Claude
  sessions, in `agents.json` order, with busy / idle from their rollout and the activity
  sparkline from its growth. The id column shows the thread, or `new` before it is known.
- **Codex models:** the right-click *Model* menu of a Codex session lists *Codex default*
  and the models in `~/.codex/models_cache.json` that Codex's picker shows; the choice is
  passed as `-m`, with the same restart-when-idle as for Claude.
- **CODEX in the usage panel:** a line with the plan and each limit window (named by its
  length: 5H, WEEK, 30D) and a pie per window, from the last `token_count` Codex wrote.

### Not yet
- A Codex session waiting for an approval shows busy, not waiting.
- The chat boxes and the Daily Summary still cover Claude sessions only.

## 2026-10-25 – model per session

### Added
- **Model in the session list's right-click menu:** *Claude default*, `fable`, `opus`,
  `sonnet` or `haiku`, the current one marked. The choice is saved as `"model"` in the
  session's `agents.json` entry and passed to `claude` as `--model` on every start and
  resume (*Claude default* removes it). An idle tab restarts on the new model at once and
  resumes the same conversation; a busy or waiting one is left running and takes the
  model at its next start. The result shows under the list.

## 2026-10-24 – one window (web version, stage 3)

### Added
- **New session from `+`:** the tab bar's `+` menu ends with *New session…*: type a name
  and press Enter, and a session with that name and a new id is added to `agents.json`
  and started in a tab (with `prompts/<name>.md` as its first message when that file
  exists). A name already in `agents.json` or an empty one is refused in the menu.
- **Status on the tabs:** each tab starts with a dot in its session's status colour
  (busy cyan, idle green, waiting yellow; the status is its tooltip). A tab not on screen
  whose session finishes (busy -> idle) or starts waiting blinks until it is shown.
- **Side by side (`⇔` at the right of the tab bar):** hides the task and session columns
  and shows two tabs next to each other at full height (about 80 columns each on a
  1440 px screen). Clicking a tab puts it in the focused pane, or focuses it when it is
  already shown; clicking a pane focuses it. `⇔` again goes back to three columns with the
  focused tab shown.

### Changed
- **Agents Launcher starts the web version:** `launch-agents.py` (Linux) and
  `launch-agents.ps1` (Windows) now only start `Session HUD/amc_web.py`, which opens the
  sessions ticked *Open on start* as tabs inside its window. No GNOME Terminal / tmux or
  Windows Terminal tabs are opened. A second click replaces the running window: on Linux
  the new window waits until the old one and its tabs have ended (up to 5 s), on Windows
  the launcher closes it as its close button does and waits up to 10 s; the conversations
  resume in the new window. Windows starts it with `pythonw` (no console); errors go
  to `Session HUD/amc-web.log`, as on Linux.
- **Old windows removed:** `show-session-hud.ps1`, `mission_control.py` and the tab
  scripts `agent.bat`, `agent.sh`, `tmux.conf` are deleted now that the web version runs
  on both Windows and Linux (they are kept in the `v1.0` tag). `agents.json`'s `"window"`
  is no longer used.
- **Install:** `install.sh` checks pywebview, ptyprocess, openpyxl and Tk (for the task
  popup) instead of GNOME Terminal and tmux. `install.ps1` no longer checks Windows
  Terminal; it checks the Python modules pywebview, pywinpty and openpyxl and offers to
  install them with pip, together with a newer `typing_extensions` (Python 3.7).
- **Desktop shortcut:** named `Agent Mission Control` instead of `Agents Launcher`; it
  still runs the Agents Launcher. On Linux (`install.sh`) it has the window's own icon; on
  Windows (`create-shortcut.ps1`) the old `Agents Launcher.lnk` is removed when it points
  at this folder's launcher.
- **README:** a Versions section (both languages) says what `v2.0` and `v1.0` are.
- **README** and `Task Manager/CLAUDE.md` describe the web window: tabs, `+` / `×`,
  double-click, resizable columns, the one `Task Reminder` chat box.

## 2026-10-24 – Linux version

### Changed
- **Sessions Manager → Session Manager:** the session is renamed everywhere: the
  session chat box's caption and default target (both HUDs), the session Agent Mission
  Control opens on first send, `Agents Launcher/prompts/Session Manager.md` (file and
  text), `agents.template.json` and the README. Entries below keep the old name. An
  existing `agents.json` entry (and on Linux its tmux session) is renamed by hand;
  otherwise the chat box opens a new `Session Manager`.
- **One branch:** the Windows and Linux files live side by side on `master`; the
  separate `linux` branch is merged in and no longer used.
- **README:** says so, in English and 繁體中文; the opening line names Windows and Linux,
  and the Agents Launcher row names GNOME Terminal with tmux for Linux.
- **Your own files out of git:** `agents.json`, `Session HUD/hud-config.json`,
  `Task Manager/tasks.md` and `Task Manager/TaskDatabase.xlsx` are no longer tracked
  (`.gitignore`), so a pull never overwrites them. The repo keeps `*.template.*` copies;
  `install.sh` / `install.ps1` make the real files from them when missing (a new session
  id for `agents.json`) and leave existing ones alone. README setup steps: install
  first, then list your tabs.

### Added
- **Linux:** the same tools run on Linux (tested on Linux Mint 22 / Cinnamon, X11) from
  Python files next to the Windows ones: `install.sh`, `Agents Launcher/launch-agents.py`
  + `agent.sh`, `Session HUD/mission_control.py`, `Task Manager/tasks.py` and
  `Daily Summary/jobs.py` (systemd user timers instead of Task Scheduler). Each tab runs
  inside tmux (`tmux -L amc`), which is how the chat boxes type into it.
- **Sessions Manager default prompt:** on a session's first run, `agent.sh` sends
  `Agents Launcher/prompts/<name>.md` as its first message, so a new `Sessions Manager`
  starts knowing its job; resumed sessions are not sent it again.
- **Task Reminder session (Linux):** the first message sent from the task chat box
  opens a `Task Reminder` tab when there is none and adds it to `agents.json`, as the
  session chat box does for `Sessions Manager`. Its first run gets
  `Agents Launcher/prompts/Task Reminder.md`: read `Task Manager/CLAUDE.md` and keep the
  task list from then on.
- **Open on start (Linux):** a tick in the session list's right-click menu, kept as
  `"autoOpen"` in `agents.json` (ticked when missing). The Agents Launcher opens only
  ticked sessions; Agent Mission Control started on its own opens the ticked ones that
  are not running yet. Sessions not listed in `agents.json` have it greyed out.
- **Web version, stage 2 (`Session HUD/amc_web.py`):** the whole Agent Mission Control in
  one window, three columns: tasks (clickable due date with a calendar, clickable status,
  the `Task Reminder` chat box), Session Monitor (usage and pies, the session list with
  sparklines, right-click Copy / Copy all rows / Open on start / Terminate, double-click
  to show that session's tab; for one running elsewhere a line above the note says so
  until the next click), and a terminal tab per `agents.json` session. The bars
  between the columns drag to resize them, and the widths are kept for the next start.
  The page's URL carries its modified time, so an edited page is not served from the
  browser cache.
  The two lines under 5H BLOCK are small grey italics, like the note under the list.
  There is no session chat box: you type into the tab itself. Tabs run `claude` on the session's fixed id like `agent.sh`
  (`--session-id` with the `prompts/<name>.md` first message on the first run, `--resume`
  later); ticked ones start with the window, `+` starts any other listed one, and a tab
  closes when its session ends (its `×`, Terminate, or `/exit`). A session already running
  elsewhere (an old tmux tab) is left there. Double-click in the list is detected by hand,
  since the list is redrawn every second. The chat boxes open
  a missing `Session Manager` / `Task Reminder` tab as before. `--agents FILE` uses
  another `agents.json`. Runs beside the Tk HUD and its tmux tabs; nothing launches it yet.
- **Shared code (`Session HUD/amc_core.py`):** paths, `agents.json`, the session registry,
  account usage and number formats, used by both `mission_control.py` and `amc_web.py`;
  no tmux and nothing Linux-only (a Windows-safe process check instead of `/proc`).
- **Web version, stage 1 prototype (`Session HUD/amc_web.py`):** one window
  (pywebview) with terminal tabs drawn by xterm.js 5.5.0 (kept in `Session HUD/web/vendor`)
  and a two-line chat box that types into the active tab. Each tab is a pseudo-terminal
  the window owns - ptyprocess on Linux, ConPTY (pywinpty) on Windows - so closing the
  window ends them. `--shell` runs shells instead of `claude`. Separate from the current
  HUD and tabs; it does not read `agents.json` yet.
- **Closing Agent Mission Control closes the agents (Linux):** closing its window ends
  every agent tab too (the whole `tmux -L amc` server); the conversations are kept, so
  the Agents Launcher resumes them. A new Agent Mission Control replacing a running one
  leaves the tabs open, and Claude sessions not started in tmux are not touched.
- **Terminate (Linux):** a session list right-click item that ends the session: its
  whole tmux session, which closes its tab, or just the Claude process when it is not
  in tmux. The conversation is kept, so the Agents Launcher can resume it later.
- **Chat boxes and Up column (Linux):** the Windows changes below, ported to
  `mission_control.py`: two-line boxes, Shift+Enter for a newline, Enter to send
  (each line ends with a backslash, then Enter), Up/Down history per box, and the Up
  column in decimal hours (`25.1 hrs`). The window is 805 px high, as on Windows.

### Fixed
- **Tabs opened by Agent Mission Control (Linux):** each session it opened (Open on
  start, or a chat box creating `Sessions Manager` / `Task Reminder`) got its own
  window, because `gnome-terminal --tab` run outside a terminal opens a new one. It now
  joins the window already showing an agent, found through `GNOME_TERMINAL_SCREEN` in a
  tmux client's environment; with none shown, the first tab opens a window and the rest
  join it.
- **Open on start (Linux):** a ticked session still alive in tmux with no terminal
  attached (e.g. after every terminal window closed) got no tab when Agent Mission
  Control started, because it counted as running. It is now opened in a tab that
  re-attaches to the tmux session, so Claude is not restarted. Sessions already shown in
  a tab, or running outside tmux, are still skipped.
- **Session list right-click menu (Linux):** it closed as soon as the right button was
  released, so it had to be held down. It now opens on release and stays open until
  an item is clicked or you click elsewhere.

## 2026-10-24 – chat box editing, pane focus

### Changed
- **Chat boxes:** two lines high; Shift+Enter inserts a newline, Enter sends. A
  multi-line message is typed into the tab the way Claude Code documents for every
  terminal (backslash, then Enter, per line). Up on the first line / Down on the last
  line walk the lines sent from that box, like a shell history (per box, per run).
  No scrollbar on the box.
- **Up column:** hours with one decimal (`25.1 hrs`), no other unit.

### Fixed
- Sending into a tab whose terminal title had changed (Claude Code stops setting it
  after a self-update) lost the keystrokes: the pane is now found by its control
  class, not its title.

## 2026-10-22 – account-wide usage

### Changed
- **Agent Mission Control – usage pies:** the 5H and WEEK pies now show the account's
  own utilization from Anthropic's OAuth usage endpoint - the numbers the Claude app
  and `/usage` show, covering every machine that shares the login - fetched once a
  minute with the token Claude Code keeps in `.credentials.json`. The 5-hour reset time
  comes from the account too. If the fetch fails the pies fall back to this machine's
  spend against `costCap5h` / `costCapWeek`, and the status line says why.
- **Usage panel:** smaller type (13 / 20 / 12 pt) and tighter rows, 166 → 140 px, so the
  headline clears the pies and the session list gets the room.

## 2026-10-22 – edit tasks and talk to sessions from the window

### Added
- **Agent Mission Control – task panel:** the due date is clickable (a small calendar;
  the day is written to `tasks.md` and synced) and so is the status (Pending / Ongoing /
  Checking / Finished written to `TaskDatabase.xlsx`; Finished ticks the task off and
  removes it from the list at once). A chat box under the list types what you enter into
  the `Task Reminder` tab.
- **Agent Mission Control – sessions:** a `Session Monitor` header, and a chat box under
  the list that types into the `Sessions Manager` tab, or into whichever session you
  double-click. Lines reach a tab as real keystrokes (the only input Claude Code's TUI
  takes): the terminal is brought to the front, the tab's pane focused through UI
  Automation, the text typed, then Enter with its scan code; focus returns to the window.
- Default window height 695 → 783 to make room for the header and the two boxes.

### Fixed
- Clicking blank space in the task panel no longer opens the calendar or status menu.
- The calendar lives in its own window: inside a `ToolStripDropDown` clicks landed on the
  wrong day.

## 2026-10-22 – Windows Snap, clean relaunch

### Changed
- **Agent Mission Control – window:** Windows Snap works now (drag to a screen edge,
  Win+Arrow) while the borderless look stays. The form is a `SnapForm` subclass: the
  sizable window styles are added after creation, the frame they imply is removed in
  `WM_NCCALCSIZE` and never painted on (de)activation, corners are square and the DWM
  border is off. Maximize fills the work area (the taskbar stays visible) and restore
  keeps the size. The process is per-monitor DPI aware, so on a second monitor with a
  different scale the window is drawn crisp instead of bitmap-stretched (which also
  produced a stray frame).
- **Agents Launcher:** a second click first closes what the previous click opened – the
  agent tabs (found by their titles through UI Automation and closed with their own
  close button, so other Windows Terminal windows are untouched) and the HUD – then
  opens the new set. `-DryRun` lists what it would close.
- **Task Manager rules (`Task Manager\CLAUDE.md`):** after a task is added, completed,
  edited or reordered, the session edits `tasks.md`, runs `sync-sheet.ps1` and stops
  there – no task list in chat; Agent Mission Control shows the tasks.

## 2026-10-20 – single tab list and one-click setup

### Added
- **`agents.json`:** one list of Claude Code tabs (name, session id, terminal window).
  Agents Launcher opens its tabs from it and Agent Mission Control takes its display
  order and names from it, so a tab is added or renamed in one place.
- **`install.bat`:** one-step setup. Checks Windows Terminal, Claude Code, Python 3, the
  ImportExcel module and the DejaVu Sans Mono font; creates the desktop shortcut; asks
  which scheduled jobs to register.

### Changed
- `Agents Launcher.bat` only calls the new `launch-agents.ps1`, which reads
  `agents.json`. Agent Mission Control re-reads the list on every refresh.

## 2026-10-20

### Changed
- **Agent Mission Control – task panel:** lists every open task in priority order
  instead of only the top five. A scrollbar appears only when the list is taller
  than the panel.
- **Task Manager rules (`Task Manager\CLAUDE.md`):** after a task is added, completed,
  edited or reordered, the Claude session lists *all* open tasks in chat and no longer
  opens the standalone Todo List popup; tasks are shown in Agent Mission Control,
  which re-reads `tasks.md` within 30 seconds. The weekday 09:30 popup stays available
  as an opt-in through `Task Manager\setup-schedule.ps1`.

### Added
- This changelog.

## 2026-10-20 – first commit (`6a6a72f`)

### Added
- **Agents Launcher:** opens Claude Code tabs in Windows Terminal, each resuming a fixed
  session with a pinned name, then starts Agent Mission Control. Includes a desktop
  shortcut creator.
- **Agent Mission Control** (`Session HUD`): task list; live sessions with status,
  60-second activity sparkline, uptime and last update; 5-hour and weekly usage pies
  measured as spend at API list price, including sub-agent transcripts.
- **Task Manager:** `tasks.md` task list with priority ranking, `TaskDatabase.xlsx`
  history with sync script, optional weekday reminder popup.
- **Daily Summary:** scheduled daily review (asks only about open items), daily summary
  and weekly summary jobs, with retry after usage-limit resets.
