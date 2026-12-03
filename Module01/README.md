
# Module 01 — Introduction and Local-First Databases

**Author:** Rachel Nokutenda Machiya  
**Course:** Databases  
**Institution:** Hochschule Bielefeld (HSBI)

---

## 1. Module Overview

This module introduces the fundamental concepts of databases and local-first software. It focuses on understanding how data is generated, stored, managed and retrieved using SQLite, Python and SQL.

The module also introduces Git and GitHub as tools for documenting practical work, managing versions and collaborating with other students.

The practical activities involve working with simulated industrial machine telemetry data, providing an introduction to how databases can be used in real engineering applications.

## 2. Learning Goals

- Understand the principles of local-first software.
- Understand the role of databases in engineering applications.
- Understand the advantages and limitations of SQLite.
- Develop basic SQL skills for storing and retrieving data.
- Generate and process telemetry data using Python.
- Understand how CSV data can be imported into a database.
- Develop skills in Git, GitHub and version control.
- Understand the importance of verifying AI-generated solutions.
- Document practical work in a reproducible and organised manner.

## 3. Personal Profile

### Task Personal Profile

As a student, I aim to develop my understanding of databases, programming and their applications in engineering.

My expectations for this course are to improve my SQL skills, understand how databases operate and become more confident in solving technical problems independently.

I also aim to improve my ability to use development tools such as Python, Visual Studio Code and GitHub while critically evaluating the information provided by AI tools.

## 4. Practical Activities

### 4.1 Portfolio and Development Environment

This activity introduces the use of GitHub for organising coursework, maintaining version history and documenting learning progress.

The development environment supports working with Python, SQLite and SQL.

### 4.2 Introduction to SQL and SQLite

This activity focuses on understanding how relational databases store information and how SQL can be used to retrieve, filter and analyse data.

### 4.3 Telemetry Data Generation

The Python telemetry generator produces simulated industrial machine readings.

The dataset represents measurements such as:

- Timestamps
- Machine identifiers
- Temperature
- Vibration
- Spindle load

**Supporting files:**

- [Telemetry generation script](./generate_telemetry.py)
- [Generated telemetry dataset](./telemetry.csv)

### 4.4 Data Ingestion

The generated CSV dataset is loaded into an SQLite database using Python.

This activity introduces the concept of a data ingestion pipeline, where information is collected, processed and stored for further analysis.

**Supporting file:**

- [Telemetry loading script](./load_telemetry.py)

### 4.5 Practical Evidence

The following screenshots and supporting materials document the practical activities associated with this module.

| Evidence | Supporting File |
| :--- | :--- |
| Task 8 | [Screenshot](./evidence01/Task%208.png) |
| Task 8.1 | [Screenshot](./evidence01/Task%208.1.png) |
| Task 8.2 | [Screenshot](./evidence01/Task%208.2.png) |
| Additional pictures | [Pictures folder](./evidence01/pictures/) |
| All supporting evidence | [Evidence folder](./evidence01/) |

## 5. Tools and Technologies

| Tool | Purpose |
| :--- | :--- |
| Python | Data generation and processing |
| SQLite | Local database storage |
| SQL | Database queries and data retrieval |
| CSV | Structured data exchange |
| Git | Version control |
| GitHub | Portfolio documentation |
| Visual Studio Code | Code development and editing |

## 6. Key Learning Outcomes

The main concepts covered in this module include:

- The relationship between raw data and databases.
- The importance of structured data storage.
- The use of Python to automate data processing.
- The role of SQL in retrieving useful information.
- The advantages of working with local databases.
- The importance of reproducibility and technical documentation.

These concepts provide a foundation for the more advanced database topics introduced in the following modules.

## 7. AI Assistance and Verification

AI tools can support learning by explaining unfamiliar concepts, interpreting error messages and suggesting possible solutions.

However, generated code and explanations should be checked against actual program outputs, database results and reliable technical documentation.

## 8. Individual Reflection

My personal reflection discusses my learning experience, challenges, achievements and areas for improvement during this module.

[Read Reflection 01](../Reflections/ref01.md)

---

## Navigation

[Main Portfolio](../README.md) |
[Next Module — Module 02](../Module02/)
