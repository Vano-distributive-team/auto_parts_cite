#!/bin/bash

BACKUP_DIR="./backups/base"
PGDATA="./data"

echo "Available backups:"
ls -la $BACKUP_DIR | grep base_

#read -p "Enter backup name to restore (or press Enter for latest): " BACKUP_NAME

if [ -z "$BACKUP_NAME" ]; then
    BACKUP_PATH="$BACKUP_DIR/latest_base"
else
    BACKUP_PATH="$BACKUP_DIR/$BACKUP_NAME"
fi

if [ ! -d "$BACKUP_PATH" ]; then
    echo "ERROR: Backup directory not found: $BACKUP_PATH"
    exit 1
fi

echo "WARNING: This will destroy all current database data!"
#read -p "Are you sure you want to continue? (yes/no): " CONFIRM
CONFIRM="yes"

if [ "$CONFIRM" != "yes" ]; then
    echo "Restore cancelled"
    exit 0
fi

# Останавливаем PostgreSQL
sudo docker compose down
#sudo systemctl stop postgresql

# Очищаем текущие данные
sudo rm -rf $PGDATA/*

# Восстанавливаем данные
sudo tar -xzf "$BACKUP_PATH/base.tar.gz" -C $PGDATA

if [ -f "$BACKUP_PATH/pg_wal.tar.gz" ]; then
    sudo mkdir -p $PGDATA/pg_wal
    sudo tar -xzf "$BACKUP_PATH/pg_wal.tar.gz" -C $PGDATA/pg_wal
fi

# Устанавливаем права
sudo chown -R postgres:postgres $PGDATA
sudo chmod -R 700 $PGDATA

# Запускаем PostgreSQL
sudo docker compose up -d

echo "Database restore completed!"
