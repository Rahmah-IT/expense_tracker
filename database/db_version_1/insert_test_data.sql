USE expense_tracker;

INSERT INTO categories (name)
VALUES ('Food'), ('Transport'), ('Shopping');

INSERT INTO expenses (category_id, amount, date, description)
VALUES
(1, 25.50, '2026-12-01', 'Lunch'),
(2, 40.00, '2026-12-02', 'Gas'),
(3, 75.00, '2026-12-03', 'Clothes');