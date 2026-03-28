CREATE TABLE gym (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    address VARCHAR(200)
);

CREATE TABLE trainer (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    specialization VARCHAR(100),
    gym_id INT,
    FOREIGN KEY (gym_id) REFERENCES gym(id)
);

CREATE TABLE client (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    phone VARCHAR(20),
    email VARCHAR(100)
);

CREATE TABLE workout (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    description TEXT,
    trainer_id INT,
    FOREIGN KEY (trainer_id) REFERENCES trainer(id)
);

CREATE TABLE schedule (
    id INT AUTO_INCREMENT PRIMARY KEY,
    workout_id INT,
    start_time DATETIME,
    end_time DATETIME,
    FOREIGN KEY (workout_id) REFERENCES workout(id)
);

CREATE TABLE membership (
    id INT AUTO_INCREMENT PRIMARY KEY,
    client_id INT,
    start_date DATE,
    end_date DATE,
    type VARCHAR(50),
    FOREIGN KEY (client_id) REFERENCES client(id)
);

CREATE TABLE attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    client_id INT,
    schedule_id INT,
    visit_time DATETIME,
    FOREIGN KEY (client_id) REFERENCES client(id),
    FOREIGN KEY (schedule_id) REFERENCES schedule(id)
);

CREATE TABLE app_user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password_hash VARCHAR(200)
);

CREATE TABLE role (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50)
);

CREATE TABLE user_role (
    user_id INT,
    role_id INT,
    PRIMARY KEY (user_id, role_id),
    FOREIGN KEY (user_id) REFERENCES app_user(id),
    FOREIGN KEY (role_id) REFERENCES role(id)
);