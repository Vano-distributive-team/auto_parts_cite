#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

ENV_FILE="$SCRIPT_DIR/../.env"
DOCKER_COMPOSE_FILE="$SCRIPT_DIR/docker-compose.yaml"

if [ ! -f "$ENV_FILE" ]; then
    echo "Ошибка: .env файл не найден по пути: $ENV_FILE"
    exit 1
fi

docker compose --env-file "$ENV_FILE" -f "${DOCKER_COMPOSE_FILE}" up -d
