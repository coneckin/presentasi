# Mengunduh engine crootss v0.6.0 ke folder vendor/ agar presentasi jalan tanpa internet.
# Jalankan sekali saat online:  powershell -ExecutionPolicy Bypass -File .\ambil-offline.ps1
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force -Path vendor | Out-Null
$base = 'https://cdn.jsdelivr.net/gh/crootss/crootss@v0.6.0'
Invoke-WebRequest "$base/crootss.min.css" -OutFile vendor/crootss.min.css
Invoke-WebRequest "$base/croot.min.js"    -OutFile vendor/croot.min.js
Get-ChildItem vendor | Format-Table Name, Length
Write-Host 'Selesai. Jalankan server lalu buka http://localhost:8080/?sidang'
