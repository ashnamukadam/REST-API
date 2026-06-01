# XML-Based REST API using Python Flask

## Overview

This project implements a REST API using Python and Flask. The API uses XML as both the request and response format and performs CRUD (Create, Read, Update, Delete) operations on employee records stored in an XML file.

## Objectives

The goal of this task was to:

* Understand how REST APIs work.
* Learn different HTTP methods.
* Build a Python-based REST API.
* Process XML request and response data.
* Implement CRUD operations.
* Explore basic API security concepts.

## Technologies Used

* Python
* Flask
* XML (xml.etree.ElementTree)
* Requests Library

## Project Structure

REST API/

├── app.py

├── employees.xml

├── requirements.txt

├── test_post.py

├── test_put.py

└── test_delete.py

## Understanding REST APIs

REST (Representational State Transfer) is an architectural style used for communication between client and server applications over HTTP.

### HTTP Methods Used

| Method | Purpose                     |
| ------ | --------------------------- |
| GET    | Retrieve employee records   |
| POST   | Add a new employee          |
| PUT    | Update an existing employee |
| DELETE | Remove an employee          |

## XML Request and Response

The API accepts employee information in XML format and returns responses in XML format.

Example Employee XML:

```xml
<employee>
    <id>1</id>
    <name>Ashna</name>
    <department>AI</department>
</employee>
```

## Implemented Features

### 1. Read Employee Data

Endpoint:

GET /employees

Returns all employee records stored in employees.xml.

### 2. Add Employee

Endpoint:

POST /employees

Adds a new employee record to the XML file.

### 3. Update Employee

Endpoint:

PUT /employees/<id>

Updates employee details based on employee ID.

### 4. Delete Employee

Endpoint:

DELETE /employees/<id>

Removes an employee from the XML file.

## Testing

The API was tested using Python scripts:

* test_post.py
* test_put.py
* test_delete.py

These scripts send XML requests to the API and verify the responses.

## Error Handling

The application includes:

* Try-except blocks
* Validation of XML data
* Appropriate HTTP response codes
* Error responses for invalid requests

## Security Concepts Studied

While implementing the API, the following security concepts were reviewed:

* Input validation
* Proper error handling
* HTTPS for secure communication
* Authentication using API Keys or JWT
* Authorization and access control
* Protection against malformed requests

## Learning Outcomes

Through this task, I learned:

* How REST APIs function
* CRUD operations using HTTP methods
* Flask application development
* XML parsing and generation
* API testing using Python requests
* Basic API security practices
* Client-server communication concepts

## Conclusion

This project successfully demonstrates a Python-based REST API that performs CRUD operations using XML request and response formats. The implementation provides a practical understanding of REST architecture, XML processing, API development, and testing.
