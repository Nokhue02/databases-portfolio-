
# Module 02 — Data Contracts & Reading Legacy Schemas (ERD Audits)

**Author:** Rachel Nokutenda Machiya  
**Course:** Databases  
**Institution:** Hochschule Bielefeld (HSBI)

---

## 1. Module Overview

This module focuses on conceptual database design, requirements analysis and the examination of existing database schemas.

The main objective is to understand how an existing database can be analysed, how relationships between entities can be reconstructed and how integrity defects can be identified and corrected.

The practical activities are based on a legacy maintenance database at Kortmann Kunststofftechnik GmbH. The database contains several design problems that affect the reliability and accuracy of its information.

## 2. Learning Goals

- Reconstruct ER and EER models from existing SQL schemas.
- Identify entities, attributes, keys, relationships and cardinalities.
- Identify database integrity defects using SQL queries.
- Distinguish between natural and surrogate keys.
- Understand the difference between entities, attributes and relationships.
- Identify violations of database normalisation principles.
- Develop code-first data contracts using Pydantic and SQLAlchemy.
- Identify business rules that are missing from an existing database schema.

## 3. Pod Study

### 3.1 Task A — Conceptual Database Modelling

This activity focuses on developing an understanding of the fundamental concepts of database modelling.

The main concepts include:

- Entities and attributes
- Primary and foreign keys
- Natural and surrogate keys
- Entity relationships
- Cardinality
- ER and EER models
- First Normal Form (1NF)

The study log contains research notes and learning activities associated with these concepts.

[View Study Log](./studylog.md)

### 3.2 Task B — From Words to ER Diagrams

This activity explores how written business requirements can be represented using Entity-Relationship diagrams.

| Relationship | Description |
| :--- | :--- |
| One-to-one (1:1) | One machine has one nameplate. |
| One-to-many (1:n) | One machine can have multiple sensors. |
| Many-to-many (m:n) | Multiple maintenance jobs can use multiple parts. |

A many-to-many relationship can be represented using a junction table.

### 3.3 Task C — Pod Discussion

This activity focuses on comparing database models, discussing different approaches and developing a shared understanding of database design concepts.

[View Study Log and Discussion Notes](./studylog.md)

## 4. Practical Lab — Legacy Schema Audit

### 4.1 Database Setup

The legacy database represents an industrial maintenance system containing information about machines, parts and maintenance jobs.

The original schema contains deliberately introduced integrity problems, including missing constraints, inappropriate data types and incorrectly represented relationships.

[View Database Setup Script](./setup.sql)

### 4.2 Task 1 — Reconstructing the ER Model

The purpose of this task is to identify the intended entities, attributes, primary keys and relationships within the legacy database.

The main entities considered are:

- Machine
- Part
- Maintenance Job
- Technician

The reconstructed ER diagram helps visualise the relationships between these entities and identify weaknesses in the original database design.

[View ER Audit](./er-audit.md)

### Entity-Relationship Diagram

![Entity-Relationship Diagram](./pictures/ER%20diagram.jpeg)

## 5. Task 2 — Identifying Integrity Defects

The purpose of this task is to investigate database integrity problems using SQL queries rather than relying only on assumptions.

### Defect 1 — Orphan Maintenance Jobs

A maintenance job references a machine that does not exist in the machine table.

**Production impact:** Maintenance records cannot be reliably associated with the correct machine.

[View Defect 1 Evidence](./defect1.txt)

### Defect 2 — Duplicate Natural Keys

The same part number appears more than once because the database does not enforce uniqueness.

**Production impact:** Duplicate records can cause inaccurate inventory and maintenance reports.

[View Defect 2 Evidence](./defect2.txt)

### Defect 3 — Incorrect Data Types

Part prices are stored as text instead of numeric values.

**Production impact:** Numeric comparisons and financial calculations may produce incorrect results.

[View Defect 3 Evidence](./defect3.txt)

### Defect 4 — Invalid Date Values

The database allows installation dates to be stored as unrestricted text.

**Production impact:** Invalid dates can affect maintenance scheduling and historical analysis.

[View Defect 4 Evidence](./defect4.txt)

### Defect 5 — Incorrect Many-to-Many Relationship

Multiple part numbers are stored as a comma-separated list in a single column.

This violates First Normal Form and prevents reliable joins between maintenance jobs and parts.

**Production impact:** Maintenance reports may exclude jobs involving multiple parts.

[View Defect 5 Evidence](./defect5.txt)

## 6. Task 3 — Code-First Data Contract

This task introduces the use of Pydantic and SQLAlchemy to express a corrected database schema in code.

Pydantic provides application-level data validation, while SQLAlchemy defines the database structure and its constraints.

The corrected schema introduces:

- Primary keys
- Foreign keys
- Unique constraints
- Appropriate data types
- NOT NULL constraints
- A junction table for many-to-many relationships

These improvements help prevent invalid records and improve the reliability of the database.

### Supporting Files

- [Python Data Contract](./contract.py)
- [Generated SQL Schema (DDL)](./emitted-ddl.sql)

## 7. Practical Evidence

The following screenshots provide supporting evidence for the practical activities.

| Evidence | Supporting File |
| :--- | :--- |
| Screenshot 1 | [View Evidence](./pictures/database1.png) |
| Screenshot 2 | [View Evidence](./pictures/database%201.2.png) |
| Screenshot 3 | [View Evidence](./pictures/database1.3.png) |
| Screenshot 4 | [View Evidence](./pictures/database1.4.png) |
| Screenshot 5 | [View Evidence](./pictures/database1.5.png) |
| ER Diagram | [View Diagram](./pictures/ER%20diagram.jpeg) |
| Additional Evidence | [Evidence Folder](./evidence02/) |

## 8. Tools and Technologies

| Tool | Purpose |
| :--- | :--- |
| SQLite | Database creation and investigation |
| SQL | Schema analysis and integrity testing |
| Python | Code-first database modelling |
| Pydantic | Application-level data validation |
| SQLAlchemy | Database schema definition |
| ER Diagrams | Visual representation of database relationships |
| Visual Studio Code | Development and documentation |
| GitHub | Portfolio and version control |

## 9. Key Learning Outcomes

This module highlights the importance of designing databases that accurately represent real-world relationships and business requirements.

A database may appear to function correctly while containing serious integrity defects. SQL queries provide a way to investigate these problems and produce evidence of their existence.

The module also demonstrates the importance of enforcing constraints at both the application and database levels.

## 10. AI Assistance and Verification

AI tools can assist with understanding database concepts, interpreting SQL queries and suggesting possible improvements to database schemas.

However, suggested solutions must be verified against actual database records, query results and practical evidence.

## 11. Individual Reflection

My personal reflection discusses my learning experience, the challenges encountered during the module and the areas in which I would like to improve.

[Read Reflection 02](../Reflections/ref02.md)

---

## Navigation

[Previous Module — Module 01](../Module01/) |
[Main Portfolio](../README.md) |
[Next Module — Module 03](../Module03/)

