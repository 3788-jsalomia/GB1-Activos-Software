#!/usr/bin/env bash
set -euo pipefail

DATABASE_PATH="${DATABASE_PATH:-/opt/payphone-lab/data/payphone-lab.mv.db}"
OUTPUT_DIRECTORY="${OUTPUT_DIRECTORY:-/opt/payphone-lab/backups}"
OFFSITE_DIRECTORY="${OFFSITE_DIRECTORY:-/mnt/offsite/payphone-lab}"

if [[ -z "${BACKUP_PASSPHRASE:-}" ]]; then
  echo "Debe definir BACKUP_PASSPHRASE antes de ejecutar el respaldo." >&2
  exit 1
fi

if [[ ! -f "$DATABASE_PATH" ]]; then
  echo "No existe la base de datos: $DATABASE_PATH" >&2
  exit 1
fi

mkdir -p "$OUTPUT_DIRECTORY"

timestamp="$(date +%Y%m%d-%H%M%S)"
plain_backup="$OUTPUT_DIRECTORY/payphone-lab-$timestamp.mv.db"
encrypted_backup="$plain_backup.enc"
hash_file="$encrypted_backup.sha256"

cp "$DATABASE_PATH" "$plain_backup"

openssl enc -aes-256-cbc -salt -pbkdf2 -iter 200000 \
  -in "$plain_backup" \
  -out "$encrypted_backup" \
  -pass env:BACKUP_PASSPHRASE

rm -f "$plain_backup"
sha256sum "$encrypted_backup" > "$hash_file"

if [[ -d "$OFFSITE_DIRECTORY" ]]; then
  cp "$encrypted_backup" "$hash_file" "$OFFSITE_DIRECTORY/"
fi

echo "Backup cifrado generado: $encrypted_backup"
echo "Hash SHA-256: $hash_file"
