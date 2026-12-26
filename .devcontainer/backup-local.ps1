# Make the backup files that .devcontainer/restore.sh loads in the codespace.
# Run on the local Windows machine, with the local PostgreSQL running (TAI-LIEU-BAN-GIAO.md, section 1):
#
#   powershell -ExecutionPolicy Bypass -File .devcontainer\backup-local.ps1
#
# Writes, into codespace-backup\ at the repo root (gitignored), for each database <db>:
#   <db>.dump               pg_dump -Fc
#   <db>_filestore.tar.gz   the folder filestore\<db> (tar keeps "/" separators, unlike Compress-Archive)
# The files hold customer data and course media with no licence to share: never commit them.
param(
    [string[]]$Databases = @('streamline_vn', 'streamline_elearning'),
    [string]$OutDir = (Join-Path (Split-Path $PSScriptRoot -Parent) 'codespace-backup')
)
$ErrorActionPreference = 'Stop'

$L = Join-Path $env:LOCALAPPDATA 'odoo-local'
$PgBin = 'C:\Program Files\PostgreSQL\19\bin'
$Conf = Join-Path $L 'odoo.conf'

function Get-ConfValue([string]$Key) {
    $line = Select-String -Path $Conf -Pattern "^\s*$Key\s*=" | Select-Object -First 1
    if (-not $line) { throw "No '$Key' in $Conf" }
    return ($line.Line -split '=', 2)[1].Trim()
}

$env:PGHOST = Get-ConfValue 'db_host'
$env:PGPORT = Get-ConfValue 'db_port'
$env:PGUSER = Get-ConfValue 'db_user'
$env:PGPASSWORD = Get-ConfValue 'db_password'
$DataDir = Get-ConfValue 'data_dir'

& "$PgBin\pg_isready.exe" -q
if ($LASTEXITCODE -ne 0) { throw "PostgreSQL is not running on $($env:PGHOST):$($env:PGPORT). Start it first (TAI-LIEU-BAN-GIAO.md, section 1)." }

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
foreach ($db in $Databases) {
    $fs = Join-Path $DataDir "filestore\$db"
    if (-not (Test-Path $fs)) { throw "No filestore for $db at $fs" }

    Write-Host "==> $db : database"
    & "$PgBin\pg_dump.exe" -Fc -f (Join-Path $OutDir "$db.dump") $db
    if ($LASTEXITCODE -ne 0) { throw "pg_dump failed for $db" }

    Write-Host "==> $db : filestore"
    & "$env:SystemRoot\System32\tar.exe" --format ustar -czf (Join-Path $OutDir "${db}_filestore.tar.gz") -C (Join-Path $DataDir 'filestore') $db
    if ($LASTEXITCODE -ne 0) { throw "tar failed for $db" }
}

Get-ChildItem $OutDir | Select-Object Name, @{ n = 'MB'; e = { [math]::Round($_.Length / 1MB, 1) } } | Format-Table -AutoSize
Write-Host "Upload every file above into .codespace-data/backup/ of the codespace, then run: bash .devcontainer/restore.sh"
