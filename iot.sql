CREATE DATABASE iot_dashboard;
USE iot_dashboard;

CREATE TABLE data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    time DATETIME,
    temperature FLOAT,
    humidity FLOAT
);

SHOW TABLES;
SELECT COUNT(*) FROM data;
SELECT * FROM data LIMIT 5;

