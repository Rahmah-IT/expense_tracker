CREATE USER IF NOT EXISTS 'expense_tracker_user'@'localhost'
IDENTIFIED BY RANDOM PASSWORD;

GRANT SELECT, INSERT, UPDATE, DELETE
ON expense_tracker.*
TO 'expense_tracker_user'@'localhost';