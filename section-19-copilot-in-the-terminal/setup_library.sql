CREATE DATABASE IF NOT EXISTS library;
USE library;

CREATE USER IF NOT EXISTS 'library_user'@'localhost'
IDENTIFIED BY 'write-your-own-password-here';

GRANT SELECT, INSERT, UPDATE, DELETE ON library.*
TO 'library_user'@'localhost';

CREATE TABLE IF NOT EXISTS book (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    `year` INT NOT NULL,
    UNIQUE (title, author, `year`)
);

CREATE TABLE IF NOT EXISTS loan (
    id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT NOT NULL,
    reader VARCHAR(255) NOT NULL,
    loan_date DATE NOT NULL,
    FOREIGN KEY (book_id) REFERENCES book(id)
);

INSERT INTO book (title, author, `year`) VALUES
    ('The Lost Key', 'Anna Bell', 2019),
    ('Night Train', 'Tom Reed', 2021),
    ('Green Hills', 'Mary Cole', 2024)
ON DUPLICATE KEY UPDATE id = id;
