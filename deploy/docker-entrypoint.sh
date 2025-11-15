#!/bin/bash
set -e

echo "Waiting for PostgreSQL to become available..."

while ! pg_isready -h db -U $POSTGRES_USER -d $POSTGRES_DB -t 1; do
    echo "PostgreSQL is unavailable - sleeping"
    sleep 2
done

echo "PostgreSQL is up - executing commands"

echo "Applying database migrations..."
python3 manage.py migrate --noinput

mkdir -p /home/app/static

echo "Collecting static files..."
python3 manage.py collectstatic --noinput

echo "All pre-start tasks completed!"

exec "$@"
