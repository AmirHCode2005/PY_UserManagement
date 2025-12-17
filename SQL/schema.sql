CREATE DATABASE IF NOT EXISTS user_management;

USE user_management;

CREATE TABLE users
(
id INT AUTO_INCREMENT PRIMARY KEY,
user_name VARCHAR(255) NOT NULL UNIQUE,
password VARCHAR(255) NOT NULL,
created_at DATETIME DEFAULT NOW()
);

CREATE TABLE activity_logs
(
id INT AUTO_INCREMENT PRIMARY KEY,
username VARCHAR(255) NOT NULL,
action VARCHAR(255) NOT NULL,
created_at DATETIME DEFAULT NOW()
);

-- Index to improve searching in activity logs
CREATE INDEX idx_activity_user
ON activity_logs(username)