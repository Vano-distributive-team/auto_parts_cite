#!/bin/bash

WAL_FILE=$1
WAL_PATH=$2
BACKUP_DIR="/backups/wal_archive"

mkdir -p $BACKUP_DIR

cp $WAL_PATH $BACKUP_DIR/$WAL_FILE

if [ $? -eq 0 ]; then
    echo "$(date): Successfully archived $WAL_FILE" >> $BACKUP_DIR/archive.log
    exit 0
else
    echo "$(date): ERROR: Failed to archive $WAL_FILE" >> $BACKUP_DIR/archive.log
    exit 1
fi
