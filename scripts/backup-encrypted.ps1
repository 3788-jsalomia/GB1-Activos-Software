param(
    [string]$DatabasePath = "C:\PayPhoneLab\data\payphone-lab.mv.db",
    [string]$OutputDirectory = "C:\PayPhoneLab\backups",
    [string]$OpenSslPath = "openssl",
    [string]$BucketDirectory = "Z:\payphone-lab-offsite"
)

$ErrorActionPreference = "Stop"

if (-not $env:BACKUP_PASSPHRASE) {
    throw "Debe definir BACKUP_PASSPHRASE como variable de entorno antes de ejecutar el respaldo."
}

if (-not (Test-Path -LiteralPath $DatabasePath)) {
    throw "No existe la base de datos: $DatabasePath"
}

New-Item -ItemType Directory -Force -Path $OutputDirectory | Out-Null

$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$plainBackup = Join-Path $OutputDirectory "payphone-lab-$timestamp.mv.db"
$encryptedBackup = "$plainBackup.enc"
$hashFile = "$encryptedBackup.sha256"

Copy-Item -LiteralPath $DatabasePath -Destination $plainBackup -Force

& $OpenSslPath enc -aes-256-cbc -salt -pbkdf2 -iter 200000 `
    -in $plainBackup `
    -out $encryptedBackup `
    -pass env:BACKUP_PASSPHRASE

Remove-Item -LiteralPath $plainBackup -Force

Get-FileHash -Algorithm SHA256 -LiteralPath $encryptedBackup |
    ForEach-Object { "$($_.Hash)  $(Split-Path -Leaf $encryptedBackup)" } |
    Set-Content -Encoding ASCII -LiteralPath $hashFile

if (Test-Path -LiteralPath $BucketDirectory) {
    Copy-Item -LiteralPath $encryptedBackup -Destination $BucketDirectory -Force
    Copy-Item -LiteralPath $hashFile -Destination $BucketDirectory -Force
}

Write-Host "Backup cifrado generado: $encryptedBackup"
Write-Host "Hash SHA-256: $hashFile"
