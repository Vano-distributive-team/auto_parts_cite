#!/bin/bash

DATE=$(date +%Y-%m-%d_%H-%M-%S)
BACKUP_DIR="/backups/base"
LOG_FILE="/backups/backup.log"

mkdir -p $BACKUP_DIR

echo "[$DATE] Starting base backup" >> $LOG_FILE

until pg_isready; do
    echo "[$DATE] Waiting for database..." >> $LOG_FILE
    sleep 2
done

# Создаем директорию для нового бэкапа
BACKUP_PATH="$BACKUP_DIR/base_$DATE"
mkdir -p $BACKUP_PATH

# Выполняем базовый бэкап
pg_basebackup -U $POSTGRES_USER -D $BACKUP_PATH -Ft -z -P -R

if [ $? -eq 0 ]; then
    echo "[$DATE] Base backup completed: base_$DATE" >> $LOG_FILE

    # Удаляем старые бэкапы, оставляем только последние 3
    ls -dt $BACKUP_DIR/base_* 2>/dev/null | tail -n +4 | xargs rm -rf 2>/dev/null || true

    cd $BACKUP_DIR
    ln -sfn "base_$DATE" "latest_base"
    echo "[$DATE] Created symlink: latest_base -> base_$DATE" >> $LOG_FILE
else
    echo "[$DATE] ERROR: Base backup failed!" >> $LOG_FILE
    exit 1
fi
