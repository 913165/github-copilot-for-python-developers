CREATE TABLE customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    city VARCHAR(50)
);

INSERT INTO customers (name, city) VALUES
('Emma Wilson', 'Leeds'),
('O''Brien', 'York'),
('Noah Carter', NULL),
('Sofia Green', 'Bristol'),
('Liam Walker', 'Manchester'),
('ChristopherAlexanderMontgomeryHarringtonMcSmithson', 'London');
