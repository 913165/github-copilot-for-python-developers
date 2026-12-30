USE bike_rental;

ALTER TABLE customers ADD credit DECIMAL(10, 2) NOT NULL DEFAULT 0;

UPDATE customers SET credit = 50 WHERE id = 1;
UPDATE customers SET credit = 10 WHERE id = 2;
