#!/bin/bash
# backup_db.sh — backup PostgreSQL 'football' DB (plain SQL)
OUTDIR="/var/backups"
TIMESTAMP=$(date +%F_%H-%M-%S)
sudo -u postgres pg_dump football > "${OUTDIR}/football_${TIMESTAMP}.sql"
# optional: remove backups older than 30 days
find "${OUTDIR}" -name "football_*.sql" -type f -mtime +30 -delete
