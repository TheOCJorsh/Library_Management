# Library Management System

A simple Python + MySQL project to manage books in a library.

## Features
- Add new books
- Search books by title
- List all books
- Delete books by ID

## Setup
1. Create the MySQL database:
   ```sql
   CREATE DATABASE library_db;
   USE library_db;
   CREATE TABLE books (
       id INT AUTO_INCREMENT PRIMARY KEY,
       title VARCHAR(255),
       author VARCHAR(255),
       ISBN VARCHAR(255)
   );