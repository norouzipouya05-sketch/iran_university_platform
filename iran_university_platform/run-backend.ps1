$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location (Join-Path $Root 'backend')
if (-not (Test-Path '.venv')) { python -m venv .venv }
. .\.venv\Scripts\Activate.ps1
if (-not (Test-Path '.venv\installed.marker')) {
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    New-Item '.venv\installed.marker' -ItemType File | Out-Null
}
python manage.py makemigrations catalog
python manage.py migrate
python manage.py bootstrap_reference_data
python manage.py runserver
