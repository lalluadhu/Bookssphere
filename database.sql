-- BookSphere: fresh installation only. Do not import into an existing database.
CREATE DATABASE library_management_system CHARACTER SET utf8mb4;
USE library_management_system;

CREATE TABLE `books` (
  `book_id` int NOT NULL,
  `Title` varchar(150) DEFAULT NULL,
  `Author` varchar(150) DEFAULT NULL,
  `category` varchar(150) DEFAULT NULL,
  `language` varchar(150) DEFAULT NULL,
  `price` int DEFAULT NULL,
  `total_copies` int DEFAULT NULL,
  `available_copies` int DEFAULT NULL,
  PRIMARY KEY (`book_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `members` (
  `member_id` int NOT NULL,
  `member_name` varchar(100) DEFAULT NULL,
  `age` int DEFAULT NULL,
  `gender` varchar(50) DEFAULT NULL,
  `phone` varchar(15) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `joined_date` date DEFAULT NULL,
  PRIMARY KEY (`member_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `loans` (
  `loan_id` int NOT NULL,
  `book_id` int DEFAULT NULL,
  `member_id` int DEFAULT NULL,
  `issue_date` date DEFAULT NULL,
  `due_date` date DEFAULT NULL,
  `return_date` date DEFAULT NULL,
  `status` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`loan_id`),
  KEY `book_id` (`book_id`),
  KEY `member_id` (`member_id`),
  CONSTRAINT `loans_ibfk_1` FOREIGN KEY (`book_id`) REFERENCES `books` (`book_id`),
  CONSTRAINT `loans_ibfk_2` FOREIGN KEY (`member_id`) REFERENCES `members` (`member_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `users` (
  `user_id` int NOT NULL,
  `username` varchar(100) NOT NULL,
  `password` varchar(250) NOT NULL,
  `role` varchar(20) NOT NULL,
  `member_id` int DEFAULT NULL,
  PRIMARY KEY (`user_id`),
  UNIQUE KEY `username` (`username`),
  KEY `member_id` (`member_id`),
  CONSTRAINT `users_ibfk_1` FOREIGN KEY (`member_id`) REFERENCES `members` (`member_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

START TRANSACTION;
INSERT INTO books (book_id, Title, Author, category, language, price, total_copies, available_copies) VALUES
(1, 'Balyakalasakhi', 'Vaikom Muhammad Basheer', 'Novel', 'Malayalam', 220, 20, 19),
(2, 'Chemmeen', 'Thakazhi Sivasankara Pillai', 'Novel', 'Malayalam', 240, 20, 19),
(3, 'Wings of Fire', 'A. P. J. Abdul Kalam and Arun Tiwari', 'Biography', 'English', 260, 20, 19),
(4, 'The Alchemist', 'Paulo Coelho', 'Fiction', 'English', 280, 20, 19),
(5, 'Harry Potter and the Philosopher''s Stone', 'J. K. Rowling', 'Fantasy', 'English', 300, 20, 19),
(6, 'Ikigai', 'Hector Garcia and Francesc Miralles', 'Self Help', 'English', 320, 20, 19),
(7, 'Aadujeevitham', 'Benyamin', 'Novel', 'Malayalam', 340, 20, 19),
(8, 'Think and Grow Rich', 'Napoleon Hill', 'Self Help', 'English', 360, 20, 20),
(9, 'Pathummayude Aadu', 'Vaikom Muhammad Basheer', 'Novel', 'Malayalam', 380, 20, 20),
(10, 'The Little Prince', 'Antoine de Saint-Exupery', 'Fiction', 'English', 400, 20, 20);

INSERT INTO members (member_id, member_name, age, gender, phone, email, joined_date) VALUES
(1, 'Demo Student 1', 21, NULL, NULL, 'student1@example.com', '2026-11-01'),
(2, 'Demo Student 2', 22, NULL, NULL, 'student2@example.com', '2026-11-01'),
(3, 'Demo Student 3', 20, NULL, NULL, 'student3@example.com', '2026-11-01'),
(4, 'Demo Student 4', 21, NULL, NULL, 'student4@example.com', '2026-11-01'),
(5, 'Demo Student 5', 22, NULL, NULL, 'student5@example.com', '2026-11-01'),
(6, 'Demo Student 6', 20, NULL, NULL, 'student6@example.com', '2026-11-01'),
(7, 'Demo Student 7', 21, NULL, NULL, 'student7@example.com', '2026-11-01'),
(8, 'Demo Student 8', 22, NULL, NULL, 'student8@example.com', '2026-11-01'),
(9, 'Demo Student 9', 20, NULL, NULL, 'student9@example.com', '2026-11-01'),
(10, 'Demo Student 10', 21, NULL, NULL, 'student10@example.com', '2026-11-01');

INSERT INTO loans (loan_id, book_id, member_id, issue_date, due_date, return_date, status) VALUES
(1, 1, 1, '2026-11-25', '2026-12-09', NULL, 'Borrowed'),
(2, 2, 2, '2026-11-25', '2026-12-09', NULL, 'Borrowed'),
(3, 3, 3, '2026-11-25', '2026-12-09', NULL, 'Borrowed'),
(4, 4, 4, '2026-11-25', '2026-12-09', NULL, 'Borrowed'),
(5, 5, 5, '2026-11-25', '2026-12-09', NULL, 'Borrowed'),
(6, 6, 6, '2026-11-25', '2026-12-09', NULL, 'Borrowed'),
(7, 7, 7, '2026-11-25', '2026-12-09', NULL, 'Borrowed'),
(8, 8, 8, '2026-11-25', '2026-12-09', '2026-12-01', 'Returned'),
(9, 9, 9, '2026-11-25', '2026-12-09', '2026-12-01', 'Returned'),
(10, 10, 10, '2026-11-25', '2026-12-09', '2026-12-01', 'Returned');

COMMIT;
-- Run create_users.py separately to create login accounts.
