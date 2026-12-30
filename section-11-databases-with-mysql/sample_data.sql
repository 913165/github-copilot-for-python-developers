USE bike_rental;

DROP TABLE IF EXISTS rentals, bikes, customers;

CREATE TABLE customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    city VARCHAR(50)
);

CREATE TABLE bikes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    free BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE rentals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    bike_id INT NOT NULL,
    start_date DATE NOT NULL,
    days INT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (bike_id) REFERENCES bikes(id)
);

INSERT INTO customers (name, city) VALUES
('Emma', 'Leeds'), ('Jack', 'York'), ('Olivia', 'Bristol'), ('Noah', 'London');

INSERT INTO bikes (name, price) VALUES
('City Star', 12.50), ('Mountain Fox', 18.00), ('Little Racer', 9.90), ('Night Rider', 22.00);

INSERT INTO rentals (customer_id, bike_id, start_date, days) VALUES
(1, 1, '2026-12-01', 3), (2, 2, '2026-12-03', 2), (3, 1, '2026-12-06', 1),
(1, 3, '2026-12-10', 5), (2, 1, '2026-12-15', 2);
