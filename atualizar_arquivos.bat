@echo off
cd /d "%~dp0"
powershell -NoProfile -Command "$r = (Get-Location).Path.Length + 1; $f = @(Get-ChildItem -Recurse -File | ForEach-Object { $_.FullName.Substring($r).Replace('\','/') } | Where-Object { $_ -match '\.(png|jpg|jpeg|webp|gif|svg|mp4|webm)$' }); Set-Content -LiteralPath 'arquivos.js' -Encoding UTF8 -Value ('window.ARQUIVOS = ' + (ConvertTo-Json -InputObject $f) + ';'); if (-not (Test-Path '.nojekyll')) { New-Item -ItemType File -Name '.nojekyll' | Out-Null }; Write-Host $f.Count 'arquivos listados'"
pause
