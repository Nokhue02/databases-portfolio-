
# Module 05 — Normalization vs. Denormalization Benchmarking Studio

**Author:** Rachel Nokutenda Machiya  
**Course:** Databases  
**Institution:** Hochschule Bielefeld (HSBI)

---

## 1. Module Overview

This module focuses on database normalization and denormalization, functional dependencies, database anomalies and query performance.

The main objective is to understand how database structure influences data integrity, storage requirements, query performance and maintenance costs.

The practical activities are based on Kortmann's machine-health dashboard, which requires information about machines, locations, technicians and maintenance costs.

The module is divided into seven practical rounds that combine theoretical knowledge with database experiments.

## 2. Table of Contents

- [Learning Goals](#3-learning-goals)
- [Round 1 — See It](#4-round-1--see-it)
- [Round 2 — Break It](#5-round-2--break-it)
- [Round 3 — Build It](#6-round-3--build-it)
- [Round 4 — Race It](#7-round-4--race-it)
- [Round 5 — Price It](#8-round-5--price-it)
- [Round 6 — Decide and Defend](#9-round-6--decide-and-defend)
- [Round 7 — Harvest and Stretch](#10-round-7--harvest-and-stretch)
- [Practical Evidence](#11-practical-evidence)
- [Module Files](#12-module-files)
- [Tools and Technologies](#13-tools-and-technologies)
- [Key Learning Outcomes](#14-key-learning-outcomes)
- [AI Assistance and Verification](#15-ai-assistance-and-verification)
- [Individual Reflection](#16-individual-reflection)

## 3. Learning Goals

- Identify functional dependencies within relational databases.
- Identify candidate keys and composite keys.
- Understand First, Second and Third Normal Form.
- Identify insertion, update and deletion anomalies.
- Design normalized relational database schemas.
- Create denormalized reporting tables.
- Compare normalized and denormalized query performance.
- Understand the influence of indexes on query execution.
- Evaluate database storage and update costs.
- Make engineering decisions based on measured results.

## 4. Round 1 — See It

### 4.1 Functional Dependencies

A functional dependency describes a relationship in which one attribute or combination of attributes determines another attribute.

The following dependencies are relevant to the database scenario:

| Functional Dependency | Explanation |
| :--- | :--- |
| job_id → machine_id | A maintenance job belongs to a machine. |
| job_id → technician | A job is associated with a technician. |
| machine_id → site | A machine determines its location. |
| part_no → part_price | A part number determines its price. |
| job_id, part_no → remaining attributes | The combination identifies a job-part record. |

It is important to distinguish dependencies guaranteed by the application domain from relationships that are only observed in a small dataset.

### 4.2 Candidate Key

The combination of `job_id` and `part_no` forms the candidate key for a job-part record in the original flat table.

This combination uniquely identifies each part associated with a maintenance job.

### 4.3 Entity-Relationship Diagram

The ER diagram provides a visual representation of the database structure and relationships between entities.

![Entity-Relationship Diagram](./evidence05/ER%20diagram%201.jpeg)

[Open ER Diagram](./evidence05/ER%20diagram%201.jpeg)

### Supporting Documentation

[Normalization Study Notes](./normalization-notes.md)

## 5. Round 2 — Break It

This round investigates problems that occur when related information is repeatedly stored in a single table.

### 5.1 Update Anomaly

An update anomaly occurs when the same information is stored in multiple records.

For example, changing the location of machine `cnc-01` requires updating every record containing that machine.

If some records are not updated, inconsistent information remains in the database.

### 5.2 Insertion Anomaly

An insertion anomaly occurs when information cannot be added independently without providing unrelated information.

For example, adding a new spare part may require creating an unnecessary maintenance job.

### 5.3 Deletion Anomaly

A deletion anomaly occurs when deleting one record unintentionally removes other useful information.

For example, deleting the last maintenance job associated with a particular part may also remove the only record of that part and its price.

### Supporting Files

- [Anomalies SQL Script](./anomalies.sql)
- [Normalization Notes](./normalization-notes.md)
- [Practical Evidence](./evidence05/)

## 6. Round 3 — Build It

### 6.1 Original Flat Database

The practical exercise uses a dataset containing:

| Dataset Component | Quantity |
| :--- | ---: |
| Maintenance jobs | 20,000 |
| Parts per job | 10 |
| Total job-part records | 200,000 |
| Machines | 50 |
| Distinct parts | 10 |

The original `flat_jobpart` table contains repeated machine, site, technician and part information.

This structure provides a starting point for investigating normalization and database performance.

### 6.2 Normal Forms

| Normal Form | Main Requirement |
| :--- | :--- |
| First Normal Form (1NF) | Each field contains a single atomic value. |
| Second Normal Form (2NF) | Non-key attributes depend on the entire candidate key. |
| Third Normal Form (3NF) | Non-key attributes do not depend transitively on the key. |

### 6.3 Normalized Database Structure

The original flat table is decomposed into four relational tables.

| Table | Primary Key | Purpose |
| :--- | :--- | :--- |
| machine | machine_id | Stores machine information and location. |
| part | part_no | Stores part information and prices. |
| job | job_id | Stores maintenance job information. |
| job_part | job_id, part_no | Connects maintenance jobs with parts. |

### 6.4 Database Relationships

- One machine can have multiple maintenance jobs.
- One maintenance job can contain multiple parts.
- One part can be associated with multiple maintenance jobs.
- The job_part table resolves the many-to-many relationship between jobs and parts.

### 6.5 Integrity Verification

After normalization, the number of job-part records should remain unchanged.

The expected row counts for the supplied dataset are:

| Table | Expected Row Count |
| :--- | ---: |
| flat_jobpart | 200,000 |
| machine | 50 |
| part | 10 |
| job | 20,000 |
| job_part | 200,000 |

Matching row counts are an initial integrity check. The reconstructed join should also be checked against the original data.

### Supporting Files

- [Database File — normalize_new.db](./normalize_new.db)
- [Database File — normalize-new.db](./normalize-new.db)
- [Normalization Notes](./normalization-notes.md)

## 7. Round 4 — Race It

This round investigates the performance difference between normalized and denormalized database designs.

### 7.1 Normalized Query

The normalized query retrieves information by joining four tables:

- machine
- job
- job_part
- part

The query calculates maintenance costs for machines and technicians within the specified reporting period.

### 7.2 Denormalized Reporting Table

The `report_jobpart` table combines information from the normalized tables into a single reporting table.

The reporting table contains:

- Job identification.
- Machine identification.
- Machine location.
- Technician.
- Part number.
- Part price.
- Maintenance date.

The objective is to reduce the number of joins required by the dashboard.

### 7.3 Query Performance Comparison

| Feature | Normalized Design | Denormalized Design |
| :--- | :--- | :--- |
| Tables queried | Four | One |
| JOIN operations | Required | Not required for the dashboard query |
| Data redundancy | Reduced | Increased |
| Record width | Generally smaller | Generally larger |
| Data consistency | Easier to maintain | Requires synchronization |
| Query performance | Depends on workload | Depends on workload |

### 7.4 Query Execution Plans

`EXPLAIN QUERY PLAN` is used to investigate how SQLite executes database queries.

The execution plans help identify:

- Table scans.
- Index usage.
- Search operations.
- Join operations.
- Temporary structures used for grouping.

### 7.5 Benchmarking Method

To make the comparison fair:

1. Run both queries once to warm the cache.
2. Execute both queries several times.
3. Alternate between the normalized and denormalized queries.
4. Record the execution times.
5. Compare the median execution times.
6. Examine the execution plans.

Denormalization does not automatically guarantee better performance. Query speed also depends on row width, indexing, caching and the cost of join operations.

### Supporting Evidence

- [Normalization Notes](./normalization-notes.md)
- [Benchmarking Evidence](./evidence05/)

## 8. Round 5 — Price It

This round investigates the cost of denormalization in terms of database updates, storage requirements and index performance.

### 8.1 Update Cost

When a machine changes location, the normalized database stores the location in one machine record.

The denormalized reporting table repeats the location across multiple records.

For the supplied dataset, the expected comparison is:

| Database Design | Rows Affected by One Machine Location Update |
| :--- | ---: |
| Normalized | 1 |
| Denormalized | 4,000 |

This demonstrates how duplicated information increases the amount of work required when updating a shared fact.

### 8.2 Storage Requirements

Normalized databases reduce unnecessary duplication by storing related information in separate tables.

Denormalized databases require additional storage because information such as machine location, technician and part price is repeated.

SQLite's `dbstat` functionality can be used to investigate storage consumption for individual database objects.

### 8.3 Index Experiment

The reporting table uses an index named `ix_report_machine`.

The experiment investigates how query performance changes when this index is removed.

An index does not always improve performance. When a query needs to access a large proportion of a table, a sequential scan may be more efficient than scanning an index and retrieving individual table records.

### 8.4 Engineering Trade-Off

| Criterion | Normalized | Denormalized |
| :--- | :--- | :--- |
| Redundancy | Lower | Higher |
| Update cost | Lower for shared facts | Higher for shared facts |
| Storage requirements | Generally lower | Generally higher |
| Reporting complexity | More joins | Fewer joins |
| Risk of inconsistent data | Lower | Higher |
| Dashboard speed | Requires measurement | Requires measurement |

### Supporting Documentation

[Normalization and Benchmarking Notes](./normalization-notes.md)

## 9. Round 6 — Decide and Defend

The engineering decision involves selecting an appropriate database design for Kortmann's machine-health dashboard.

A normalized database is suitable for transactional operations because it reduces redundancy and makes shared information easier to maintain.

A separate denormalized reporting table may be useful for analytical workloads when benchmark results demonstrate a meaningful performance improvement.

However, the reporting table must remain synchronized with the original database.

Possible synchronization methods include:

- Database triggers.
- Scheduled rebuilding of the reporting table.
- Application-controlled refresh operations.
- Materialized views in database systems that support them.

The final recommendation should consider measured query performance, storage requirements, update costs and the consequences of outdated reporting data.

### Supporting Documentation

[Normalization Notes and Engineering Decisions](./normalization-notes.md)

## 10. Round 7 — Harvest and Stretch

This round focuses on identifying interesting concepts, unexpected results and questions that emerged during the practical activities.

Topics for further investigation include:

- Using CROSS JOIN to generate large datasets.
- The difference between storing prices as TEXT and REAL.
- The influence of SELECT DISTINCT on database decomposition.
- The relationship between indexes and query performance.
- Measuring storage requirements using dbstat.
- Understanding why denormalization does not always improve query speed.
- Maintaining consistency between transactional and reporting tables.

The optional stretcher introduces DuckDB as an alternative analytical database engine.

This provides a connection to Module 6a, which investigates analytical database performance.

## 11. Practical Evidence

The following screenshots and diagrams provide supporting evidence for the practical activities.

| Evidence | Supporting File |
| :--- | :--- |
| Screenshot 5.0 | [View Evidence](./evidence05/database%205.0.png) |
| Screenshot 5.1 | [View Evidence](./evidence05/database%205.1.png) |
| Screenshot 5.2 | [View Evidence](./evidence05/database%205.2.png) |
| Screenshot 5.3 | [View Evidence](./evidence05/database%205.3.png) |
| Screenshot 5.4 | [View Evidence](./evidence05/database%205.4.png) |
| Screenshot 5.5 | [View Evidence](./evidence05/database%205.5.png) |
| Screenshot 5.6 | [View Evidence](./evidence05/database%205.6.png) |
| Entity-Relationship Diagram | [View Diagram](./evidence05/ER%20diagram%201.jpeg) |

[View Complete Evidence Folder](./evidence05/)

## 12. Module Files

| File | Description |
| :--- | :--- |
| [anomalies.sql](./anomalies.sql) | SQL script for investigating database anomalies. |
| [normalization-notes.md](./normalization-notes.md) | Study notes and normalization documentation. |
| [normalize_new.db](./normalize_new.db) | SQLite database file used in the module. |
| [normalize-new.db](./normalize-new.db) | Additional SQLite database file. |
| [evidence05](./evidence05/) | Practical screenshots and ER diagram. |
| [Evidence README](./evidence05/README.md) | Supporting evidence documentation. |

## 13. Tools and Technologies

| Tool | Purpose |
| :--- | :--- |
| SQLite | Relational database management |
| SQL | Database creation, manipulation and querying |
| ER Diagrams | Visual representation of database relationships |
| EXPLAIN QUERY PLAN | Investigation of query execution |
| Indexes | Investigation of query performance |
| dbstat | Database storage analysis |
| Visual Studio Code | Development and documentation |
| GitHub | Version control and portfolio documentation |
| ChatGPT | Learning support and troubleshooting |

## 14. Key Learning Outcomes

This module demonstrates that database design involves balancing data integrity, performance, storage requirements and maintenance costs.

Normalization reduces unnecessary duplication and helps prevent insertion, update and deletion anomalies.

Denormalization can simplify reporting queries but introduces additional storage requirements and synchronization responsibilities.

Another important learning outcome is that indexes and denormalized tables do not automatically improve query performance.

Engineering decisions should therefore be supported by practical experiments and measured results rather than assumptions.

## 15. AI Assistance and Verification

AI tools were used as learning support for understanding functional dependencies, normalization, database relationships and SQL queries.

The module emphasises the importance of distinguishing between assumptions, theoretical expectations and actual experimental results.

AI-generated explanations should be evaluated against the database structure, query execution plans and practical measurements.

## 16. Individual Reflection

My individual reflection discusses my learning experience, the challenges I encountered and my understanding of the trade-offs between normalization and denormalization.

[Read Reflection 05](../Reflections/ref05.md)

---

## Navigation

[Previous Module — Module 04](../Module04/) |
[Main Portfolio](../README.md) |
[Next Module — Module 06a](../Module06a/)
