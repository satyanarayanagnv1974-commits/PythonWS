DROP table employees;
CREATE TABLE employees (
    employee_id int,       -- Unique ID for each employee
    name VARCHAR(50) NOT NULL,                  -- First name, required
    department VARCHAR(100) NOT NULL,               -- Email, must be unique
    title VARCHAR(15),                         -- Optional phone number
    hire_date DATE NOT NULL,                          -- Date of hiring
    salary DECIMAL(10, 2) CHECK (salary >= 0),        -- Salary with validation
    location varchar(20) NOT NULL,
    manager_id VARCHAR(100) NOT NULL
);

CREATE TABLE department (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE,
    location VARCHAR(100)
);