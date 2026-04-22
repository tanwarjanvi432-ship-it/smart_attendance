CREATE DATABASE smart_attendance_db;
USE smart_attendance_db;
DROP DATABASE attendance_db;
CREATE TABLE Student (
    student_id INT PRIMARY KEY,
    name VARCHAR(50),
    course VARCHAR(50),
    year INT
);

CREATE TABLE Subject (
    subject_id INT PRIMARY KEY,
    subject_name VARCHAR(50)
);

CREATE TABLE Attendance (
    attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    subject_id INT,
    date DATE,
    status VARCHAR(10),
    FOREIGN KEY (student_id) REFERENCES Student(student_id),
    FOREIGN KEY (subject_id) REFERENCES Subject(subject_id)
);

INSERT INTO Student VALUES (1, 'Rahul', 'BTech AIML', 2);
INSERT INTO Student VALUES (2, 'Priya', 'BTech AIML', 2);
INSERT INTO Student VALUES (3, 'Mehak', 'BTech AIML', 2);
INSERT INTO Student VALUES (4, 'Janvi', 'BTech AIML', 2);
INSERT INTO Student VALUES (5, 'Mohit', 'BTech AIML', 2);
INSERT INTO Student VALUES (6, 'Riya', 'BTech AIML', 2);


INSERT INTO Subject VALUES (101, 'DBMS');
INSERT INTO Subject VALUES (102, 'AI');

INSERT INTO Attendance (student_id, subject_id, date, status)
VALUES (1, 101, '2026-04-20', 'Present');

INSERT INTO Attendance (student_id, subject_id, date, status)
VALUES (2, 101, '2026-04-20', 'Absent');

INSERT INTO Attendance (student_id, subject_id, date, status)
VALUES (3, 101, '2026-04-20', 'Present');

INSERT INTO Attendance (student_id, subject_id, date, status)
VALUES (4, 101, '2026-04-20', 'Present');

INSERT INTO Attendance (student_id, subject_id, date, status)
VALUES (5, 102, '2026-04-20', 'Absent');

INSERT INTO Attendance (student_id, subject_id, date, status)
VALUES (6, 101, '2026-04-20', 'Present');






SELECT * FROM Student;

SELECT s.name, sub.subject_name, a.date, a.status
FROM Attendance a
JOIN Student s ON a.student_id = s.student_id
JOIN Subject sub ON a.subject_id = sub.subject_id;

SELECT student_id,
COUNT(CASE WHEN status='Present' THEN 1 END)*100.0/COUNT(*) AS percentage
FROM Attendance
GROUP BY student_id;

CREATE TABLE Users (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(50)
);

INSERT INTO Users VALUES ('admin', '1234');



