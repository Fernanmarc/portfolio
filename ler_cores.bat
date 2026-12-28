@echo off
cd /d "%~dp0"
powershell -NoProfile -Command "$o = @{}; Get-ChildItem -LiteralPath 'meus-projetos\identidade-visual' -Directory | ForEach-Object { $t = Join-Path $_.FullName 'cores.txt'; if (Test-Path -LiteralPath $t) { $o[$_.Name] = @([regex]::Matches((Get-Content -LiteralPath $t -Raw), '(?<![0-9A-Za-z])[0-9A-Fa-f]{6}(?![0-9A-Za-z])') | ForEach-Object { '#' + $_.Value }); Write-Host $_.Name $o[$_.Name].Count 'cores' } }; Set-Content -LiteralPath 'cores.js' -Encoding UTF8 -Value ('window.CORES = ' + (ConvertTo-Json -InputObject $o -Depth 3) + ';')"
pause
