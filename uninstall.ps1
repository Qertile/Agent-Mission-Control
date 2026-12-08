<#
    Removes Agent Mission Control from this PC: what install.ps1 set up, then this folder.
      1. the "Agent Mission Control" shortcut on the desktop, when it points into this folder;
      2. its scheduled jobs (Claude Daily Review, Claude Daily Summary, Claude Weekly Summary,
         TaskHUD-Weekday-0930), when they run scripts of this folder;
      3. its temp files (%TEMP%\amc-*: pasted and uploaded files, installer scripts);
      4. this folder, with your own files in it (agents.json, hud-config.json, tasks.md,
         TaskDatabase.xlsx, pins, reports).
    It asks once before removing anything. Left in place, as other programs may use them:
    Claude Code, Codex, Antigravity, Python and its modules, ImportExcel, the font, and the
    AI tools' own conversation history (%USERPROFILE%\.claude, .codex).
#>
$root = $PSScriptRoot

# Agent Mission Control still running from this folder: its tabs' sessions would be cut off,
# and Windows keeps its files open.
$running = Get-CimInstance Win32_Process -Filter "Name like 'python%'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like "*$root*" }
if ($running) {
    Write-Host "Agent Mission Control is running from this folder. Close it first (its window's X), then run uninstall.bat again." -ForegroundColor Yellow
    return
}

$desktop = [Environment]::GetFolderPath('Desktop')
$lnkPath = Join-Path $desktop 'Agent Mission Control.lnk'
$sh = New-Object -ComObject WScript.Shell
$lnk = if ((Test-Path $lnkPath) -and $sh.CreateShortcut($lnkPath).TargetPath -like "$root\*") { $lnkPath } else { $null }

$jobNames = 'Claude Daily Review', 'Claude Daily Summary', 'Claude Weekly Summary', 'TaskHUD-Weekday-0930'
$jobs = @($jobNames | ForEach-Object { Get-ScheduledTask -TaskName $_ -ErrorAction SilentlyContinue } |
    Where-Object { ($_.Actions | ForEach-Object { "$($_.Execute) $($_.Arguments)" }) -join ' ' -like "*$root*" })

$temp = @(Get-ChildItem $env:TEMP -Filter 'amc-*' -Force -ErrorAction SilentlyContinue)

Write-Host "`nThis removes Agent Mission Control from this PC:" -ForegroundColor Cyan
if ($lnk) { Write-Host "  shortcut   $lnk" }
foreach ($j in $jobs) { Write-Host "  scheduled  $($j.TaskName)" }
if ($temp.Count) { Write-Host "  temp       $($temp.Count) item(s) $env:TEMP\amc-*" }
Write-Host "  folder     $root" -ForegroundColor Yellow
Write-Host "             (with your agents.json, settings, tasks, pins and reports: they cannot be brought back)" -ForegroundColor Yellow
Write-Host "Left in place: Claude Code, Codex, Antigravity, Python and its modules, ImportExcel, the font, and the AI tools' conversations."
$answer = Read-Host "`nRemove all of the above? Type yes to go on"
if ($answer -notmatch '^(y|yes)$') { Write-Host 'Nothing was removed.'; return }

if ($lnk) { Remove-Item $lnk -Force; Write-Host "  Removed    $lnk" }
foreach ($j in $jobs) { Unregister-ScheduledTask -TaskName $j.TaskName -Confirm:$false; Write-Host "  Removed    $($j.TaskName)" }
foreach ($t in $temp) { Remove-Item $t.FullName -Recurse -Force -ErrorAction SilentlyContinue }
if ($temp.Count) { Write-Host "  Removed    $env:TEMP\amc-*" }

# The folder last, from outside it, once this script has ended: Windows does not delete a
# folder a running program is in. Tried every 2 s for 3 minutes, until it is gone.
$rd = "for /l %i in (1,1,90) do @(timeout /t 2 /nobreak >nul & rd /s /q `"$root`" 2>nul & if not exist `"$root`" exit)"
Start-Process cmd.exe -ArgumentList '/c', $rd -WorkingDirectory $env:TEMP -WindowStyle Hidden
Write-Host "  Removing   $root (in a few seconds)"
Write-Host "`nDone." -ForegroundColor Green
