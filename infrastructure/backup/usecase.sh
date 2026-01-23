echo "0. Creating folders for container mounting."
echo ""

./create_folders.sh

echo ""
echo "1. Update data directory using postgres."
echo ""

docker compose up -d
docker compose down

echo ""
echo "3. Apply reservation configuration."
echo ""

cp ./postgresql.conf.example ./data/postgresql.conf
docker compose up -d

echo ""
echo "4. Creating dummy data."
echo ""

sleep 2;
PGPASSWORD=changeme psql -h localhost -U bookstore_user -d bookstore -p 5555 -f ./dummy_data.sql

echo ""
echo "4. Making base (full) backup."
echo ""

sleep 2;
docker compose exec postgres /scripts/backup_base.sh

echo ""
echo "5. Dropping table."
echo ""

PGPASSWORD=changeme psql -h localhost -U bookstore_user -d bookstore -p 5555 -f ./drop_data.sql

echo ""
echo "6. Restoring backup."
echo ""

sleep 1;
./base_restore.sh

echo ""
echo "7. Backup restoring."
echo ""

sleep 1;
PGPASSWORD=changeme psql -h localhost -U bookstore_user -d bookstore -p 5555 -c "SELECT * FROM books"
