#!/bin/bash

set -e
set -o pipefail

cd "$(dirname "$0")"

mkdir -p logs

echo "Creating database..."
mysql -u root -p < db_version_1/create_database.sql 2>&1 | tee logs/create_database.log

echo "Creating user..."
mysql -u root -p < db_version_1/create_user.sql 2>&1 | tee logs/create_user.log

echo "Creating tables..."
mysql -u root -p < db_version_1/create_tables.sql 2>&1 | tee logs/create_tables.log

echo "Inserting test data..."
 mysql -u root -p < db_version_1/insert_test_data.sql 2>&1 | tee logs/insert_test_data.log

echo "Database initialization completed."