#!/bin/bash

# Скрипт для проверки доступных бэкапов

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKUP_BASE="$SCRIPT_DIR/backups"
BASE_BACKUP_DIR="$BACKUP_BASE/base"
WAL_ARCHIVE_DIR="$BACKUP_BASE/wal_archive"
LATEST_BASE_BACKUP="$BASE_BACKUP_DIR/latest_base"

echo "=== Информация о бэкапах ==="

# Информация о базовых бэкапах
echo -e "\n📦 Базовые бэкапы:"
if [ -L "$LATEST_BASE_BACKUP" ]; then
    latest_path=$(readlink -f "$LATEST_BASE_BACKUP")
    echo "   Latest: $(basename "$latest_path")"

    # Время создания бэкапа из имени директории
    backup_name=$(basename "$latest_path")
    if [[ $backup_name =~ base_([0-9-]+)_([0-9-]+) ]]; then
        backup_time="${BASH_REMATCH[1]} ${BASH_REMATCH[2]//-/:}"
        echo "   Время бэкапа: $backup_time"
    fi
else
    echo "   Latest: не найден"
fi

# Список всех бэкапов
echo -e "\n📂 Все базовые бэкапы:"
find "$BASE_BACKUP_DIR" -maxdepth 1 -type d -name "base_*" | sort | while read -r dir; do
    if [ -d "$dir" ]; then
        echo "   $(basename "$dir")"
    fi
done

# Информация о WAL архивах
echo -e "\n📊 WAL архивы:"
wal_count=$(find "$WAL_ARCHIVE_DIR" -name "*.gz" -o -name "*.backup" 2>/dev/null | wc -l)
echo "   Количество WAL файлов: $wal_count"

if [ "$wal_count" -gt 0 ]; then
    echo -e "\n   Первые 5 WAL файлов:"
    find "$WAL_ARCHIVE_DIR" -name "*.gz" -o -name "*.backup" 2>/dev/null | sort | head -5 | while read -r file; do
        echo "   $(basename "$file")"
    done

    echo -e "\n   Последние 5 WAL файлов:"
    find "$WAL_ARCHIVE_DIR" -name "*.gz" -o -name "*.backup" 2>/dev/null | sort | tail -5 | while read -r file; do
        echo "   $(basename "$file")"
    done
fi

# Информация из лога
echo -e "\n📋 Последние записи в логе бэкапов:"
if [ -f "$BACKUP_BASE/backup.log" ]; then
    tail -10 "$BACKUP_BASE/backup.log"
else
    echo "   Лог бэкапов не найден"
fi

# Проверка Docker
echo -e "\n🐳 Статус Docker Compose:"
if command -v docker compose &> /dev/null; then
    docker compose -f "$SCRIPT_DIR/docker-compose.yml" ps postgres 2>/dev/null || echo "   Сервис postgres не найден"
else
    echo "   docker compose не установлен"
fi
