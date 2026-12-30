CREATE DATABASE plant_shop;

CREATE USER 'plant_user'@'localhost' IDENTIFIED BY 'fern@2026';

GRANT ALL PRIVILEGES ON plant_shop.* TO 'plant_user'@'localhost';
