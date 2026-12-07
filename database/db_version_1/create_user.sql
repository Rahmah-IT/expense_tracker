CREATE USER IF NOT EXISTS 'expense_tracker_user'@'localhost'
IDENTIFIED BY 'CHANGE_ME';

GRANT SELECT, INSERT, UPDATE, DELETE
ON expense_tracker.*
TO 'expense_tracker_user'@'localhost';