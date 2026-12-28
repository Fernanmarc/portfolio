@echo off
cd /d "%~dp0"
powershell -NoProfile -Command "$f = @(Get-ChildItem -LiteralPath 'empresas-participei' -File | Where-Object { $_.Extension -match '^\.(png|jpg|jpeg|webp|svg)$' } | Sort-Object Name | ForEach-Object { $_.Name }); Set-Content -LiteralPath 'empresas.js' -Encoding UTF8 -Value ('window.EMPRESAS = ' + (ConvertTo-Json -InputObject $f) + ';'); Write-Host $f.Count 'logos listados em empresas.js'"
pause
