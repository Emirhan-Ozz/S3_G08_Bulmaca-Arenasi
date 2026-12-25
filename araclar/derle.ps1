param([string]$OutputDir = 'dist',[string]$BuildDir = 'build')
$ErrorActionPreference = 'Stop'
$python = if ($env:ARENA_PYTHON) { $env:ARENA_PYTHON } else { 'python' }
$spec = (Get-ChildItem -File -Filter '*.spec' | Select-Object -First 1).FullName
& $python -m PyInstaller --noconfirm --distpath $OutputDir --workpath $BuildDir $spec
if ($LASTEXITCODE -ne 0) { throw 'Game build failed' }
$game = (Get-ChildItem -LiteralPath $OutputDir -Filter 'Bulmaca Arenas*.exe' | Select-Object -First 1).FullName
& $python -m PyInstaller --noconfirm --onefile --windowed --workpath $BuildDir --specpath $BuildDir --distpath $OutputDir --name Bulmaca-Arenasi-Kurulum --icon "$PWD/kod/art/arena.ico" --add-data "$game;." --add-data "$PWD/kod/art/arena.ico;." "$PWD/araclar/kurulum.py"
if ($LASTEXITCODE -ne 0) { throw 'Setup build failed' }
Compress-Archive -LiteralPath $game -DestinationPath (Join-Path $OutputDir 'Bulmaca-Arenasi-Tasinabilir.zip') -Force
