# Install the job-apply kit on Windows: create your private folders, copy the skills to your agent, run the self-test.
# Usage: powershell -ExecutionPolicy Bypass -File install.ps1
#        $env:JAK_SKILLS_DIR = "$HOME\.codex\skills"; .\install.ps1   (any other agent that reads SKILL.md folders)
$ErrorActionPreference = "Stop"
$Kit = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Kit
# prefer the py launcher; skip the Microsoft Store "python" stub in WindowsApps, which only opens the Store
$Py = (Get-Command py -ErrorAction SilentlyContinue)
if (-not $Py) { $Py = Get-Command python -All -ErrorAction SilentlyContinue | Where-Object { $_.Source -notlike "*\WindowsApps\*" } | Select-Object -First 1 }
if (-not $Py) { Write-Host "Python 3.9+ is required: https://www.python.org/downloads/"; exit 1 }

if (-not (Test-Path config.env)) { Copy-Item config.example.env config.env }
foreach ($d in "my\cv", "my\recall", "data") { New-Item -ItemType Directory -Force -Path $d | Out-Null }
if (-not (Test-Path my\profile.json)) { Copy-Item templates\profile.example.json my\profile.json }
if (-not (Test-Path my\answers.json)) { Copy-Item templates\answers.example.json my\answers.json }

# skills folder: environment variable first, then JAK_SKILLS_DIR= in config.env, then the Claude Code default
$Dest = $env:JAK_SKILLS_DIR
if (-not $Dest) {
    $line = Get-Content config.env | Where-Object { $_ -match '^JAK_SKILLS_DIR=' } | Select-Object -Last 1
    if ($line) { $Dest = ($line -replace '^JAK_SKILLS_DIR=', '').Trim().Trim('"') }
}
if ($Dest -and $Dest.StartsWith("~")) { $Dest = $HOME + $Dest.Substring(1) }
if (-not $Dest) { $Dest = Join-Path $HOME ".claude\skills" }
New-Item -ItemType Directory -Force -Path $Dest | Out-Null
$KitFwd = $Kit -replace '\\', '/'
Get-ChildItem skills -Directory | ForEach-Object {
    $target = Join-Path $Dest $_.Name
    if (Test-Path (Join-Path $target "SKILL.md")) { $bak = Join-Path $target ("SKILL.md.bak." + (Get-Date -Format yyyyMMddHHmmss)); Copy-Item (Join-Path $target "SKILL.md") $bak; Write-Host "note: existing $target\SKILL.md backed up to $bak" }
    New-Item -ItemType Directory -Force -Path $target | Out-Null
    $text = [IO.File]::ReadAllText((Join-Path $_.FullName "SKILL.md")).Replace("{{JAK_HOME}}", $KitFwd)
    [IO.File]::WriteAllText((Join-Path $target "SKILL.md"), $text, (New-Object Text.UTF8Encoding $false))
}
Write-Host "skills installed to $Dest"
$PyArgs = @(); if ($Py.Name -like "py*.exe" -and $Py.Name -notlike "python*") { $PyArgs = @("-3") }
& $Py.Source @PyArgs scripts\selftest.py
exit $LASTEXITCODE
