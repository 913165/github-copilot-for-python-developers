-- Create the database.
CREATE DATABASE bike_rental;

-- Create the local user.
CREATE USER 'bike_user'@'localhost' IDENTIFIED BY 'ride-2026';

-- Grant rights only on this database.
GRANT ALL PRIVILEGES ON bike_rental.* TO 'bike_user'@'localhost';
