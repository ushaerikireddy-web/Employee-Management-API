# Employee Management API

A simple **Employee Management REST API** built using **Python, FastAPI, SQLAlchemy, Pydantic, and MySQL**.

This project allows users to manage employee records through REST API endpoints. It supports creating, reading, updating, and deleting employee information.

The API also validates employee data, prevents duplicate email addresses, and returns proper error messages when an employee is not found or invalid data is provided.

---

## 1. Technologies Used

* Python
* FastAPI
* SQLAlchemy
* Pydantic
* MySQL
* PyMySQL
* Uvicorn

---

## 2. Project Features

This application provides the following features:

* Add a new employee
* View all employees
* View an employee by ID
* Update employee details
* Delete an employee
* Validate email format
* Prevent duplicate email addresses
* Validate salary
* Validate experience
* Check whether an employee ID exists
* Handle API errors
* Store employee information in MySQL
* Use SQLAlchemy ORM for database operations
* Test APIs using Swagger UI

---

## 3. Project Structure

```text
Employee-Management-API/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
└── README.md
```

### `main.py`

Contains the FastAPI application and API endpoints.

It handles:

* GET requests
* POST requests
* PUT requests
* DELETE requests
* Validation checks
* Error handling

### `database.py`

Contains the MySQL connection and SQLAlchemy configuration.

### `models.py`

Contains the SQLAlchemy model used to create and work with the `employees` database table.

### `schemas.py`

Contains Pydantic models used to validate data received from the API.

### `README.md`

Contains the project documentation and instructions for running and testing the application.

---

# 4. How the Project Works

The application follows this flow:

```text
Client
   ↓
FastAPI
   ↓
Pydantic Validation
   ↓
SQLAlchemy
   ↓
PyMySQL
   ↓
MySQL Database
```

For example, when a user sends a request to add an employee:

```text
User sends employee data
        ↓
FastAPI receives the request
        ↓
Pydantic validates the data
        ↓
SQLAlchemy sends the data to MySQL
        ↓
MySQL stores the employee
        ↓
FastAPI sends the result back to the user
```

---

# 5. Database Setup

This project uses **MySQL**.

The database name used in this project is:

```text
company_db
```

Create the database using:

```sql
CREATE DATABASE company_db;
```

If you are using XAMPP:

1. Open XAMPP.
2. Start MySQL.
3. Open phpMyAdmin.
4. Create a database named `company_db`.

---

## Database Connection

The MySQL connection is configured in `database.py`:

```python
DATABASE_URL = "mysql+pymysql://root:@localhost:3306/company_db"
```

The connection contains:

| Setting       | Value      |
| ------------- | ---------- |
| Database      | MySQL      |
| Database Name | company_db |
| Username      | root       |
| Password      | Empty      |
| Host          | localhost  |
| Port          | 3306       |
| Driver        | PyMySQL    |

If your MySQL username, password, or port is different, change the `DATABASE_URL`.

---

# 6. Database Table

The application uses an `employees` table.

The table contains:

| Column     | Data Type | Purpose             |
| ---------- | --------- | ------------------- |
| id         | Integer   | Unique employee ID  |
| name       | String    | Employee name       |
| email      | String    | Employee email      |
| department | String    | Employee department |
| salary     | Float     | Employee salary     |
| experience | Float     | Employee experience |

The `id` is the primary key, and the `email` is configured as unique.

The table is created automatically when the application starts:

```python
Base.metadata.create_all(bind=engine)
```

So you only need to create the database `company_db`. The application can create the required table.

---

# 7. Install Required Packages

First, check whether Python is installed:

```bash
python --version
```

Install the required packages:

```bash
pip install fastapi uvicorn sqlalchemy pymysql "pydantic[email]"
```

These packages are used for:

| Package    | Purpose                                  |
| ---------- | ---------------------------------------- |
| FastAPI    | Creates the REST API                     |
| Uvicorn    | Runs the FastAPI application             |
| SQLAlchemy | Communicates with the database using ORM |
| PyMySQL    | Connects Python to MySQL                 |
| Pydantic   | Validates incoming data                  |

---

# 8. Start the Application

After setting up MySQL and installing the packages, open the terminal inside the project folder.

Run:

```bash
uvicorn main:app --reload
```

You should see output similar to:

```text
INFO:     Uvicorn running on http://127.0.0.1:8000
```

This means the FastAPI application is running successfully.

The application address is:

```text
http://127.0.0.1:8000
```

---

# 9. Open Swagger UI

FastAPI automatically provides an interactive API testing page called **Swagger UI**.

Open this address in your browser:

```text
http://127.0.0.1:8000/docs
```

Swagger displays all the available API endpoints.

You will see:

```text
GET     /employees
GET     /employee/{emp_id}
POST    /employee
PUT     /employee/{emp_id}
DELETE  /employee/{emp_id}
```

You can test the APIs directly from this page without writing a separate frontend application.

---

# 10. API Endpoints

| Method | Endpoint             | Purpose            |
| ------ | -------------------- | ------------------ |
| GET    | `/employees`         | Get all employees  |
| GET    | `/employee/{emp_id}` | Get one employee   |
| POST   | `/employee`          | Add an employee    |
| PUT    | `/employee/{emp_id}` | Update an employee |
| DELETE | `/employee/{emp_id}` | Delete an employee |

---

# 11. Create an Employee

## POST `/employee`

This endpoint adds a new employee to the database.

### Request

```json
{
    "name": "Usha",
    "email": "usha@gmail.com",
    "department": "Python",
    "salary": 35000,
    "experience": 1
}
```

### What happens?

1. FastAPI receives the data.
2. Pydantic checks the data.
3. The email format is checked.
4. The salary and experience values are checked.
5. The API checks whether the email already exists.
6. If everything is valid, the employee is saved in MySQL.

### Output

```json
{
    "Message": "Added Successfully...!!!",
    "Record": {
        "ID": 1,
        "Name": "Usha",
        "Email": "usha@gmail.com",
        "Department": "Python",
        "Salary": 35000,
        "Experiance": 1
    }
}
```

The database now contains the new employee.

---

# 12. Get All Employees

## GET `/employees`

This endpoint returns all employees stored in the database.

### Request

```text
GET http://127.0.0.1:8000/employees
```

### Example Output

```json
[
    {
        "id": 1,
        "name": "Usha",
        "email": "usha@gmail.com",
        "department": "Python",
        "salary": 35000,
        "experience": 1
    },
    {
        "id": 2,
        "name": "Siva",
        "email": "siva@gmail.com",
        "department": "Java",
        "salary": 40000,
        "experience": 2
    }
]
```

The API returns all employee records available in the database.

---

# 13. Get Employee by ID

## GET `/employee/{emp_id}`

This endpoint returns one employee using the employee ID.

### Example

```text
GET /employee/1
```

### Output

```json
{
    "ID": 1,
    "Name": "Usha",
    "Email": "usha@gmail.com",
    "Department": "Python",
    "Salary": 35000,
    "Experiance": 1
}
```

### If the Employee Does Not Exist

For example:

```text
GET /employee/10
```

If employee ID `10` does not exist, the API returns:

```json
{
    "detail": "Employee_ID 10 not found..."
}
```

Status code:

```text
404 Not Found
```

---

# 14. Update an Employee

## PUT `/employee/{emp_id}`

This endpoint updates an existing employee.

For example:

```text
PUT /employee/1
```

### Request Body

```json
{
    "name": "Usha Erikireddy",
    "email": "usha@gmail.com",
    "department": "Python",
    "salary": 40000,
    "experience": 2
}
```

### Output

```json
{
    "Message": "Employee details Updated Successfully...",
    "Updated Employee": {
        "ID": 1,
        "Name": "Usha Erikireddy",
        "Email": "usha@gmail.com",
        "Department": "Python",
        "Salary": 40000,
        "Experiance": 2
    }
}
```

The employee information in MySQL is updated.

---

# 15. Delete an Employee

## DELETE `/employee/{emp_id}`

This endpoint removes an employee from the database.

For example:

```text
DELETE /employee/1
```

### Output

```json
{
    "Message": "Employee deleted Successfully...!!!",
    "Deleted Employee": {
        "ID": 1,
        "Name": "Usha",
        "Email": "usha@gmail.com",
        "Department": "Python",
        "Salary": 35000,
        "Experiance": 1
    }
}
```

The employee is removed from the database.

---

# 16. Data Validation

Pydantic is used to make sure the data received by the API is valid.

The schema is:

```python
class Employee(BaseModel):
    name: str
    email: EmailStr
    department: str
    salary: float = Field(ge=0)
    experience: int = Field(ge=0)
```

### Email Validation

The email must be in a valid format.

Example:

```text
usha@gmail.com
```

An invalid value such as:

```text
usha@gmail
```

will be rejected.

### Salary Validation

Salary cannot be negative.

For example:

```json
"salary": -5000
```

is not accepted.

### Experience Validation

Experience cannot be negative.

For example:

```json
"experience": -1
```

is not accepted.

---

# 17. Duplicate Email Check

Each employee must have a unique email address.

For example, if this employee already exists:

```json
{
    "name": "Usha",
    "email": "usha@gmail.com",
    "department": "Python",
    "salary": 35000,
    "experience": 1
}
```

Trying to create another employee with:

```text
usha@gmail.com
```

will be rejected.

Example response:

```json
{
    "detail": "Eamil usha@gmail.com already exists..."
}
```

Status code:

```text
400 Bad Request
```

---

# 18. Error Handling

The API handles common errors using `HTTPException`.

### Employee Not Found

```text
404 Not Found
```

Used when the requested employee ID does not exist.

### Duplicate Email

```text
400 Bad Request
```

Used when an email is already registered.

### Invalid Input

FastAPI and Pydantic automatically return a validation error when the request data does not match the required format.

For example:

```json
{
    "name": "Usha",
    "email": "wrong-email",
    "department": "Python",
    "salary": -5000,
    "experience": -1
}
```

This request will not be accepted because the email, salary, and experience values are invalid.

---

# 19. SQLAlchemy and Database Operations

SQLAlchemy is used as the ORM.

ORM means **Object Relational Mapping**.

It allows the application to work with database records using Python classes instead of writing SQL queries for every operation.

For example:

```python
employee = db.query(models.Employees).filter(
    models.Employees.id == emp_id
).first()
```

This searches for an employee using the employee ID.

A database session is opened before performing database operations:

```python
db = sessionLocker()
```

After the operation is completed, the session is closed:

```python
db.close()
```

---

# 20. CRUD Operations

This project implements the complete CRUD process.

```text
CREATE
   ↓
POST /employee

READ
   ↓
GET /employees
GET /employee/{emp_id}

UPDATE
   ↓
PUT /employee/{emp_id}

DELETE
   ↓
DELETE /employee/{emp_id}
```

CRUD stands for:

* **Create** – Add a new employee
* **Read** – View employee information
* **Update** – Modify employee information
* **Delete** – Remove an employee

---

# 21. Complete Testing Process

The easiest way to test the project is through Swagger UI.

### Step 1 — Start MySQL

Open XAMPP and start MySQL.

### Step 2 — Make Sure the Database Exists

Create:

```text
company_db
```

### Step 3 — Start FastAPI

Run:

```bash
uvicorn main:app --reload
```

### Step 4 — Open Swagger

Go to:

```text
http://127.0.0.1:8000/docs
```

### Step 5 — Add an Employee

Open:

```text
POST /employee
```

Click **Try it out**.

Enter:

```json
{
    "name": "Usha",
    "email": "usha@gmail.com",
    "department": "Python",
    "salary": 35000,
    "experience": 1
}
```

Click **Execute**.

You should receive a successful response containing the newly created employee ID.

### Step 6 — View Employees

Open:

```text
GET /employees
```

Click **Try it out** and then **Execute**.

The employee you created should appear in the response.

### Step 7 — View One Employee

Open:

```text
GET /employee/{emp_id}
```

Enter:

```text
1
```

Click **Execute**.

The details of employee ID `1` will be displayed.

### Step 8 — Update the Employee

Open:

```text
PUT /employee/{emp_id}
```

Enter:

```text
1
```

Use:

```json
{
    "name": "Usha Erikireddy",
    "email": "usha@gmail.com",
    "department": "Python",
    "salary": 40000,
    "experience": 2
}
```

Click **Execute**.

The employee information will be updated.

### Step 9 — Delete the Employee

Open:

```text
DELETE /employee/{emp_id}
```

Enter:

```text
1
```

Click **Execute**.

The employee will be deleted from the database.

---

# 22. Complete Project Flow

The complete project process can be understood as:

```text
Create MySQL Database
        ↓
Create FastAPI Project
        ↓
Configure MySQL Connection
        ↓
Create SQLAlchemy Model
        ↓
Create Pydantic Schema
        ↓
Create API Endpoints
        ↓
Start FastAPI Server
        ↓
Open Swagger UI
        ↓
Send API Request
        ↓
Validate Request Data
        ↓
Perform Database Operation
        ↓
Return API Response
```

---

# 23. Sample Data

The following employee records can be used while testing the API.

### Employee 1

```json
{
    "name": "Usha",
    "email": "usha@gmail.com",
    "department": "Python",
    "salary": 35000,
    "experience": 1
}
```

### Employee 2

```json
{
    "name": "Siva",
    "email": "siva@gmail.com",
    "department": "Java",
    "salary": 40000,
    "experience": 2
}
```

### Employee 3

```json
{
    "name": "Pravi",
    "email": "pravi@gmail.com",
    "department": "Testing",
    "salary": 30000,
    "experience": 1
}
```

---

# 24. What I Learned From This Project

This project helped me practice:

* Creating REST APIs with FastAPI
* Understanding HTTP methods
* Creating GET, POST, PUT, and DELETE endpoints
* Connecting FastAPI with MySQL
* Using SQLAlchemy ORM
* Creating database models
* Using Pydantic schemas
* Validating request data
* Validating email addresses
* Checking duplicate records
* Managing database sessions
* Performing CRUD operations
* Handling missing records
* Using HTTP status codes
* Handling errors with `HTTPException`
* Testing APIs using Swagger UI

---

# 25. Future Improvements

The project can be extended with:

* Employee search
* Pagination
* Department filtering
* Salary filtering
* Authentication
* JWT authorization
* Better response models
* Automated API testing
* Logging
* Docker support
* Cloud deployment

---

# 26. Author

**Usha Erikireddy**

GitHub:

https://github.com/ushaerikireddy-web

---

# 27. Conclusion

The **Employee Management API** is a FastAPI project that demonstrates how a REST API can communicate with a MySQL database.

The application provides complete CRUD operations for employee records.

It also demonstrates:

```text
FastAPI
   +
Pydantic
   +
SQLAlchemy
   +
PyMySQL
   +
MySQL
```

The project covers the complete process from creating the database and connecting it to FastAPI, to validating data, performing CRUD operations, handling errors, and testing the API using Swagger UI.
