
# Module 04 — Data Integrity, Constraints & Edge Triggers

**Author:** Rachel Nokutenda Machiya  
**Course:** Databases  
**Institution:** Hochschule Bielefeld (HSBI)

---

## 1. Module Overview

This module focuses on maintaining data integrity and ensuring that databases store accurate, consistent and reliable information.

The main objective is to understand how database rules can be enforced directly within the database rather than relying entirely on application code.

The practical activities are based on Wittkamp's machine-shop telemetry system, where sensor readings are stored locally using SQLite.

The module introduces constraints, generated columns, UPSERT operations, triggers and access control in a local-first database environment.

## 2. Learning Goals

- Understand the different layers of data integrity.
- Create tables using appropriate SQL constraints.
- Understand STRICT typing in SQLite.
- Use generated columns to calculate derived values.
- Prevent duplicate records using UPSERT.
- Implement automatic alarm and audit triggers.
- Investigate the performance cost of triggers.
- Understand database access control without a server.
- Verify database behaviour through practical testing.

## 3. Pod Study — Integrity Has Layers

### 3.1 Types of Data Integrity

| Integrity Type | Purpose | SQL Mechanism |
| :--- | :--- | :--- |
| Entity Integrity | Ensures records are identifiable and complete. | PRIMARY KEY, NOT NULL, UNIQUE |
| Referential Integrity | Ensures relationships reference existing records. | FOREIGN KEY |
| Domain Integrity | Ensures values satisfy defined rules. | CHECK, generated columns, triggers |

### 3.2 Database Constraints

| Constraint | Purpose |
| :--- | :--- |
| PRIMARY KEY | Uniquely identifies each record. |
| FOREIGN KEY | Maintains valid relationships between tables. |
| NOT NULL | Prevents missing values. |
| UNIQUE | Prevents duplicate values or combinations. |
| CHECK | Ensures values satisfy specified conditions. |
| STRICT | Enforces declared data types. |

### 3.3 Acceptance Testing

The acceptance test investigates the difference between constrained and unconstrained database tables.

An unconstrained table can accept incorrect values without producing an error.

Examples of invalid data include:

- Physically impossible temperatures.
- Text entered into numerical columns.
- Invalid sensor references.
- Duplicate sensor records.
- Unsupported measurement types.

Applying appropriate constraints allows the database to reject invalid information before it is stored.

### 3.4 Pod Study Documentation

The study notes contain supporting information about database integrity, practical investigations and learning activities.

[View Integrity Notes](./integrity-notes.md)

## 4. Practical Lab — Make the Database Refuse to Lie

### 4.1 Database Setup

The practical database represents a local machine-monitoring system that collects and processes sensor readings.

The database contains the following main tables:

| Table | Purpose |
| :--- | :--- |
| sensor | Stores sensor information and measurement types. |
| reading | Stores sensor measurements and timestamps. |
| alarm | Records readings that exceed defined thresholds. |
| audit | Records changes made to existing readings. |

The database also uses a generated column called `energy_j`, which calculates a value from the reading and its measurement interval.

The expression used in the exercise is:

energy_j = value × interval_s

### Supporting Files

- [Database Setup Script](./set.sql)
- [Edge Database](./edge.db)
- [Sensor Readings CSV](./readings.csv)

## 5. Task 1 — Proving That Constraints Work

This task investigates whether database constraints successfully reject invalid records.

The practical tests include:

| Test | Expected Database Behaviour |
| :--- | :--- |
| Valid sensor reading | Accepted |
| Temperature of 9,000 degrees Celsius | Rejected by CHECK |
| Text in a numerical column | Rejected by STRICT typing |
| Non-existent sensor reference | Rejected by FOREIGN KEY |
| Duplicate machine and metric combination | Rejected by UNIQUE |

The purpose of these tests is to demonstrate that database constraints actively protect stored information.

An error message during an invalid insertion can provide evidence that the database is enforcing its rules correctly.

### Supporting Evidence

- [Database Setup Script](./set.sql)
- [Integrity Notes](./integrity-notes.md)
- [Practical Evidence](./evidence04/)

## 6. Task 2 — Idempotent Edge Ingestion with UPSERT

This task focuses on preventing duplicate sensor readings when data is imported more than once.

In a local-first system, readings may be replayed after a network interruption. Without appropriate controls, this can result in duplicate records.

A unique combination of `sensor_id` and `ts` is used to identify individual readings.

UPSERT allows the database to:

- Insert a reading when it does not already exist.
- Update an existing reading when a conflict occurs.
- Prevent duplicate records during repeated ingestion.

The Python ingestion script imports sensor readings from a CSV file using SQLite.

The objective is to ensure that importing the same dataset repeatedly does not unnecessarily increase the number of records.

### Supporting Files

- [Python Ingestion Script](./ingest.py)
- [Sensor Readings CSV](./readings.csv)
- [Edge Database](./edge.db)

## 7. Task 3 — Triggers for Alarms and Audit

This task introduces database triggers that automatically perform operations when specified events occur.

### 7.1 Vibration Alarm Trigger

The vibration alarm trigger monitors newly inserted sensor readings.

When a vibration reading exceeds 2.0 mm/s, an alarm record is automatically created.

| Condition | Database Action |
| :--- | :--- |
| Vibration reading above 2.0 mm/s | Create an alarm record |
| Vibration reading at or below 2.0 mm/s | No vibration alarm created |

This demonstrates how database rules can be enforced automatically without depending on application code.

### 7.2 Audit Trigger

The audit trigger records updates made to the value of an existing sensor reading.

The audit table stores information such as:

- Reading identification number.
- Previous value.
- Updated value.
- Time of the update.

This provides a record of changes and improves the traceability of database operations.

### 7.3 Trigger Performance Benchmark

Triggers introduce additional operations during database writes.

The benchmark investigates the performance difference between inserting 10,000 readings with and without the alarm trigger.

The purpose is to understand the trade-off between automatic integrity enforcement and database performance.

### Supporting Files

- [Trigger Benchmark Script](./trigger_benchmark.py)
- [Database Setup Script](./set.sql)
- [Edge Database](./edge.db)

## 8. Task 4 — Access Control Without a Server

Unlike server-based database systems, SQLite does not provide built-in user roles and GRANT permissions.

Access control in an embedded database environment can instead be managed using:

- File permissions.
- Read-only database connections.
- Query-only connections.
- Views that expose selected information.

### 8.1 Machine Health View

The `machine_health` view provides summarised information about machine sensor readings.

It is designed to display:

- Machine identification.
- Measurement type.
- Maximum recorded value.
- Number of readings.

### 8.2 Read-Only Access

A read-only database connection allows information to be retrieved while preventing modifications to the database.

This is useful when users require access to reports but should not modify the underlying records.

### 8.3 SQLite and PostgreSQL Comparison

| Feature | SQLite | PostgreSQL |
| :--- | :--- | :--- |
| Architecture | Embedded database | Server-based database |
| User Management | External access controls | Built-in users and roles |
| Permissions | File and connection permissions | GRANT and REVOKE |
| Read-Only Access | Read-only connection | User privileges |
| Typical Application | Local-first systems | Multi-user applications |

File-based access control is suitable for many local applications, while server-based permissions provide more detailed control for systems with multiple users.

### Supporting Documentation

[View Integrity Notes](./integrity-notes.md)

## 9. Practical Evidence

The following screenshots provide supporting evidence for the practical activities in this module.

| Evidence | Supporting File |
| :--- | :--- |
| Screenshot 4.0 | [View Evidence](./evidence04/database%204.0.png) |
| Screenshot 4.1 | [View Evidence](./evidence04/database%204.1.png) |
| Screenshot 4.2 | [View Evidence](./evidence04/database%204.2.png) |
| Screenshot 4.3 | [View Evidence](./evidence04/database%204.3.png) |
| Screenshot 4.4 | [View Evidence](./evidence04/database%204.4.png) |
| Screenshot 4.5 | [View Evidence](./evidence04/database%204.5.png) |
| Screenshot 4.6 | [View Evidence](./evidence04/database%204.6.png) |
| Screenshot 4.7 | [View Evidence](./evidence04/database%204.7.png) |
| Screenshot 4.8 | [View Evidence](./evidence04/database%204.8.png) |

[View Complete Evidence Folder](./evidence04/)

## 10. Module Files

| File | Description |
| :--- | :--- |
| [set.sql](./set.sql) | SQL database setup script. |
| [edge.db](./edge.db) | SQLite database for sensor readings. |
| [ingest.py](./ingest.py) | Python script for importing sensor readings. |
| [readings.csv](./readings.csv) | Sensor measurement dataset. |
| [integrity-notes.md](./integrity-notes.md) | Study notes and integrity documentation. |
| [trigger_benchmark.py](./trigger_benchmark.py) | Script for measuring trigger performance. |
| [evidence04](./evidence04/) | Practical screenshots and supporting evidence. |

## 11. Tools and Technologies

| Tool | Purpose |
| :--- | :--- |
| SQLite | Local database management |
| SQL | Database definition and manipulation |
| Python | Data ingestion and benchmarking |
| CSV | Storage and exchange of sensor readings |
| Database Triggers | Automatic database operations |
| ChatGPT | Learning support and troubleshooting |
| Visual Studio Code | Development and documentation |
| GitHub | Version control and portfolio documentation |

## 12. Key Learning Outcomes

This module demonstrates that database integrity is an important part of designing reliable systems.

Constraints protect databases from invalid information, while UPSERT helps prevent duplicate records during repeated data ingestion.

Triggers allow databases to perform automatic operations, such as generating alarms and recording updates.

Another important learning outcome is that an error is not always an indication that something has gone wrong. In some situations, an error demonstrates that the database is functioning correctly and enforcing its rules.

## 13. AI Assistance and Verification

AI tools were used as learning support for understanding database constraints, interpreting error messages and troubleshooting SQL and Python code.

The module emphasises the importance of verifying AI-generated explanations through practical database tests.

Understanding why a database accepts or rejects a particular operation is more important than simply obtaining a working solution.

## 14. Individual Reflection

My individual reflection discusses my learning experience, the challenges I encountered, the importance of database integrity and my understanding of constraints, triggers and access control.

[Read Reflection 04](../Reflections/ref04.md)

---

## Navigation

[Previous Module — Module 03](../Module03/) |
[Main Portfolio](../README.md) |
[Next Module — Module 05](../Module05/)
