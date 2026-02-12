# 🏢 Employee Management System (Python OOP)

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

A robust, menu-driven **Employee Management System** built using **Python Object-Oriented Programming (OOP)** principles. This project demonstrates key concepts such as **Inheritance**, **Encapsulation**, and **Polymorphism** to manage different tiers of personnel (Persons, Employees, and Managers).

---

## 📑 Table of Contents
- [About the Project](#-about-the-project)
- [Key Features](#-key-features)
- [OOP Concepts Used](#-oop-concepts-used)
- [Screenshots](#-screenshots)
- [Installation & Usage](#-installation--usage)
- [Project Structure](#-project-structure)

---

## 📖 About the Project

This system allows users to interactively create and manage records for different types of individuals within an organization. It features a continuous loop menu that lets users perform multiple operations without restarting the program, ensuring a smooth user experience.

---

## 🚀 Key Features

* **User-Friendly Interface:** Clear, console-based menu for navigation.
* **Data Entry:** Create records for:
    * 👤 **Person:** Basic details (Name, Age).
    * 💼 **Employee:** Professional details (ID, Salary) extending Person.
    * 👔 **Manager:** Executive details (Department) extending Employee.
* **Data Retrieval:** View specific details for any created object.
* **Validation:** Input handling for numeric fields (Age, Salary).

---

## 🧠 OOP Concepts Used

1.  **Inheritance:**
    * `Person` is the base class.
    * `Employee` inherits from `Person`.
    * `Manager` inherits from `Employee`.
2.  **Encapsulation:**
    * Uses private attributes (e.g., `__salary`, `__employee_id`) to protect sensitive data.
    * Getter and Setter methods are used to access these private fields.
3.  **Polymorphism:**
    * The `display()` method is overridden in each child class to show relevant details specific to that role.

---

## 📸 Screenshots

Here is a glimpse of the application in action:

### 1. Creating Person & Employee Records
User creates a basic Person and an Employee with salary details.
![Create Person and Employee](screenshot/s1.png)

### 2. Creating a Manager
Creating a Manager record which creates a specialized object with a specific department.
![Create Manager](screenshot/s2.png)

### 3. Displaying Details & Exiting
Viewing the stored data using the polymorphic `display()` function and exiting the system.
![Display Details](screenshot/s3.png)

---

## 🛠 Installation & Usage

### Prerequisites
* Python 3.x installed on your system.

### Running the Project
1.  **Clone or Download** the repository.
2.  Ensure your folder structure looks like this:
    ```text
    /ProjectFolder
    ├── Project5.py
    ├── README.md
    └── screenshot/
        ├── s1.png
        ├── s2.png
        └── s3.png
    ```
3.  **Run the script** via terminal or command prompt:
    ```bash
    python Project5.py
    ```

---

## 📂 Project Structure

```python
class Person:
    # Base class for Name and Age
    ...

class Employee(Person):
    # Inherits Person
    # Adds Employee ID and Salary (Private variables)
    ...

class Manager(Employee):
    # Inherits Employee
    # Adds Department
    ...