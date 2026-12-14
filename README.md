# SmartCare – Patient Management System

**A Desktop-Based Healthcare Management Application**

![Python](https://img.shields.io/badge/Python-3.x-blue)
![PyQt6](https://img.shields.io/badge/GUI-PyQt6-green)
![Database](https://img.shields.io/badge/Database-PostgreSQL-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Status-Development-orange)

---

## 1. Project Overview

SmartCare is a desktop-based Patient Management System developed to support the digital management of healthcare operations.

The application provides a centralised environment for managing patient information, healthcare staff, medical records, appointments, user accounts, audit logs and operational reports.

It is designed to improve the organisation, accessibility, accuracy and security of healthcare information while reducing reliance on manual record-keeping.

SmartCare uses Python and PyQt6 to provide a graphical user interface, PostgreSQL for relational data management, and an object-oriented architecture to support modularity, maintainability and code reuse.

## 2. Project Objectives

The main objectives of SmartCare are to:

- Digitise patient registration and record management.
- Maintain organised patient and healthcare staff information.
- Manage medical records and treatment information.
- Schedule and monitor patient appointments.
- Implement role-based access control.
- Maintain audit logs for accountability.
- Generate operational reports and statistics.
- Apply object-oriented programming principles.
- Provide reliable and structured database operations.

## 3. Core Features

| Module | Description |
|---|---|
| Authentication | Secure user login and account authentication. |
| Patient Management | Register, search, view and manage patient information. |
| Medical Records | Maintain patient diagnoses, symptoms, treatments and notes. |
| Staff Management | Manage healthcare staff profiles and departments. |
| Appointment Management | Schedule, search and update appointments. |
| User Management | Manage application users, roles and account status. |
| Role-Based Access | Restrict application functionality according to user permissions. |
| Audit Logs | Record important activities performed within the system. |
| Reports & Analytics | Display operational statistics and management reports. |

## 4. Technology Stack

### Programming Language
- Python

### Graphical User Interface
- PyQt6

### Database
- PostgreSQL

### Database Connectivity
- psycopg2
- Python database service layer

### Development Concepts
- Object-Oriented Programming (OOP)
- Relational Database Management
- Modular Software Architecture
- Role-Based Access Control
- Database Transactions
- Audit Logging

### Development Tools
- Visual Studio Code
- Git
- GitHub
- PostgreSQL / Supabase

## 5. System Architecture

SmartCare follows a modular, service-oriented application structure.

The system separates user-interface components, business logic, data models and database operations to reduce dependencies between application components.

### Architectural Layers

**1. Presentation Layer**

Responsible for displaying the graphical interface and receiving user interactions.

Examples:
- Patient Dashboard
- Appointment Management Window
- Medical Records Window
- Staff Management Window
- User Management Window

**2. Service Layer**

Responsible for application operations and business rules.

Examples:
- Patient Service
- Appointment Service
- Staff Service
- Authentication Service
- Audit Service

**3. Model Layer**

Defines the application's principal data objects and their behaviours.

Examples:
- Person
- Patient
- Staff
- MedicalRecord

**4. Database Layer**

Responsible for database connectivity, SQL execution, data retrieval and persistence.

**5. Database Layer Infrastructure**

PostgreSQL provides relational storage, constraints and structured relationships between application entities.

### General Application Flow

```text
             USER
               |
               v
       PyQt6 User Interface
               |
               v
        Application Services
               |
               v
          Data Models
               |
               v
        Database Layer
               |
               v
       PostgreSQL Database
```

## 6. Object-Oriented Programming Implementation

SmartCare applies the four fundamental principles of object-oriented programming.

### 6.1 Encapsulation

Encapsulation is implemented through private or protected-style attributes and controlled access using Python properties.

Example:

```python
class MedicalRecord:

    def __init__(self, patient_id, diagnosis):
        self.patient_id = patient_id
        self._diagnosis = diagnosis

    @property
    def diagnosis(self):
        return self._diagnosis
```

The diagnosis is accessed through a property rather than directly exposing the internal attribute.

### 6.2 Inheritance

Inheritance allows specialised classes to reuse attributes and methods from a parent class.

Example:

```python
class Patient(Person):
    pass


class Staff(Person):
    pass
```

Both Patient and Staff inherit common personal information and functionality from Person.

### 6.3 Abstraction

The Person class uses Python's Abstract Base Class mechanism.

```python
from abc import ABC, abstractmethod

class Person(ABC):

    @abstractmethod
    def get_details(self):
        pass
```

This establishes a common interface that subclasses must implement.

### 6.4 Polymorphism

Different subclasses implement the `get_details()` method according to their specific responsibilities.

For example:
- Patient returns patient-specific information.
- Staff returns healthcare staff information.

The same method name supports different implementations.

## 7. Database Management

SmartCare uses PostgreSQL as its relational database management system.

The database stores information required by the application's operational modules.

Principal data entities include:

- Patients
- Staff
- Medical Records
- Appointments
- Users
- Audit Logs

Database operations are handled through the application's database and service layers.

The application uses SQL operations to retrieve, insert, update and delete records.

Database constraints and relationships should be used to maintain data integrity.

## 8. Security and Access Control

SmartCare incorporates security-related features to support controlled access to application information.

These include:

- User authentication.
- Role-based permissions.
- Password hashing.
- Account activation and deactivation.
- Failed-login tracking and account locking.
- Audit logging.
- Controlled access to management modules.

Sensitive database credentials must be stored in environment variables rather than hardcoded into application source files.

**Security note:** A production deployment should also enforce database permissions, encrypted connections, secure session management and appropriate protection of sensitive patient information.

## 9. Project Structure

The following illustrates the main application modules based on the supplied implementation. Additional folders may exist in the complete repository.

```text
SmartCare/
│
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── patient.py
│   ├── staff.py
│   └── medical_record.py
│
├── services/
│   ├── database.py
│   ├── patient_service.py
│   ├── staff_service.py
│   ├── appointment_service.py
│   ├── auth_service.py
│   └── audit_service.py
│
├── ui/
│   ├── login_window.py
│   ├── patient_dashboard.py
│   ├── medical_records.py
│   ├── appointment_management.py
│   ├── staff_management.py
│   ├── register_patient.py
│   ├── user_management.py
│   ├── audit_logs.py
│   └── reports_dashboard.py
│
├── database/
│   └── SQL scripts
│
├── tests/
│   └── Application tests
│
├── assets/
│   └── smartcare_logo.png
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── main.py
├── README.md
└── LICENSE
```

## 10. Installation and Setup

### Prerequisites

Ensure the following software is installed:

- Python 3.x
- PostgreSQL or a Supabase PostgreSQL project
- Git
- Visual Studio Code or another Python IDE

### Step 1: Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate into the project directory:

```bash
cd SmartCare
```

### Step 2: Create a Virtual Environment

```bash
py -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the appropriate project directory.

Example:

```env
PGHOST=your_database_host
PGPORT=5432
PGDATABASE=your_database_name
PGUSER=your_database_user
PGPASSWORD=your_database_password
```

Replace the example values with your actual PostgreSQL connection details.

Never commit the actual `.env` file to GitHub.

### Step 5: Configure the Database

Ensure PostgreSQL is running and the required database schema has been deployed.

Verify that all required tables, relationships, constraints and database routines exist before launching the application.

### Step 6: Run SmartCare

From the directory containing the application's entry-point file:

```bash
py main.py
```

The application should launch its authentication interface.

## 11. Testing

Testing is important to ensure the reliability and correctness of SmartCare.

The following testing areas should be covered:

| Testing Area | Purpose |
|---|---|
| Unit Testing | Verify individual classes and methods. |
| Integration Testing | Verify communication between services and the database. |
| Authentication Testing | Verify login and account security. |
| Functional Testing | Verify patient, staff and appointment operations. |
| Database Testing | Verify constraints, relationships and data integrity. |
| GUI Testing | Verify interface interactions and navigation. |
| Access Control Testing | Verify role-based permissions. |

Run the project's available tests using the relevant test files or test framework.

For example:

```bash
py -m pytest
```

This command assumes pytest is installed and the tests are compatible with it.

## 12. Sustainable Development Goals (SDGs)

SmartCare can contribute to the following United Nations Sustainable Development Goals:

| SDG | Goal | Project Contribution |
|---|---|---|
| SDG 3 | Good Health and Well-being | Supports organised patient information and healthcare administration. |
| SDG 9 | Industry, Innovation and Infrastructure | Promotes digital innovation through a computerised healthcare management system. |
| SDG 16 | Peace, Justice and Strong Institutions | Encourages accountability, controlled access and reliable administrative records. |

The strongest alignment is SDG 3 because the system is designed to support healthcare information management and administrative efficiency.

## 13. Authors and Contributors

SmartCare was developed as an academic software engineering project.

**Project Authors**

| No. | Full Name | Role |
|---|---|---|
| 1 | N'koya Kabba | Project Developer |
| 2 | Hashiatu Nyallay | Project Developer |
| 3 | Fatim Daramy | Project Developer |
| 4 | Emmaneul Kaiyande | Project Developer |

**Academic Institution:** [Institution Name]

**Programme:** [Programme Name]

**Academic Year:** 2026/2027

All project contributors should be acknowledged according to their actual contributions.

## 14. Future Improvements

Potential future enhancements include:

- Patient appointment reminders.
- Prescription and pharmacy management.
- Advanced reporting and analytics.
- Secure patient record access.
- Backup and recovery mechanisms.
- Integration with laboratory systems.
- Improved dashboard visualisation.
- Web-based or mobile access.
- Stronger audit and compliance controls.

## 15. License

SmartCare is an open-source software project licensed under the **MIT License**.

The MIT License permits anyone to:

- Use the software for personal or commercial purposes.
- Copy and distribute the software.
- Modify and adapt the source code.
- Merge the software into other projects.
- Sublicense and sell copies of the software.

The following conditions apply:

- The original copyright notice must be included in all copies or substantial portions of the software.
- The MIT License permission notice must accompany the software.

See the [LICENSE](LICENSE) file in the root directory for the complete license terms.

**Copyright (c) 2026 SmartCare Development Team.**
