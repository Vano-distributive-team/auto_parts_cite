#!/bin/bash

DATE=$(date +%Y-%m-%d_%H-%M-%S)
BACKUP_DIR="/backups/dumps"
LOG_FILE="/backups/backup.log"

mkdir -p $BACKUP_DIR

echo "[$DATE] Starting logical backup" >> $LOG_FILE

until pg_isready; do
    echo "[$DATE] Waiting for database..." >> $LOG_FILE
    sleep 2
done

pg_dump -U $POSTGRES_USER -d $POSTGRES_DB -Fc > $BACKUP_DIR/bookstore_$DATE.dump

if [ $? -eq 0 ]; then
    echo "[$DATE] Logical backup completed: bookstore_$DATE.dump" >> $LOG_FILE

    ls -t $BACKUP_DIR/bookstore_*.dump 2>/dev/null | tail -n +8 | xargs rm -f 2>/dev/null || true

    ln -sf $BACKUP_DIR/bookstore_$DATE.dump $BACKUP_DIR/latest.dump 2>/dev/null || true
else
    echo "[$DATE] ERROR: Logical backup failed!" >> $LOG_FILE
    exit 1
fi
