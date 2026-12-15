$ErrorActionPreference = 'Stop'
if (-not (Get-Command python -ErrorAction SilentlyContinue)) { throw 'Python پیدا نشد. ابتدا Python 3.11 یا جدیدتر را نصب کنید.' }
if (-not (Get-Command node -ErrorAction SilentlyContinue)) { throw 'Node.js پیدا نشد. ابتدا نسخه LTS را از https://nodejs.org نصب کنید.' }
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$BackendScript = Join-Path $Root 'run-backend.ps1'
$FrontendScript = Join-Path $Root 'run-frontend.ps1'
Start-Process -FilePath 'powershell.exe' -ArgumentList "-NoExit -ExecutionPolicy Bypass -File `"$BackendScript`""
Start-Sleep -Seconds 2
Start-Process -FilePath 'powershell.exe' -ArgumentList "-NoExit -ExecutionPolicy Bypass -File `"$FrontendScript`""
Write-Host 'Backend: http://127.0.0.1:8000/admin/' -ForegroundColor Green
Write-Host 'Frontend: http://localhost:5173/' -ForegroundColor Green
Write-Host 'برای ساخت حساب مدیر، در پنجره بک‌اند یا ترمینال جداگانه اجرا کنید: python manage.py createsuperuser' -ForegroundColor Yellow
