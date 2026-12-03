# Module 2 — Study Log
## Data Contracts and Reading Legacy Schemas (ERD Audits)

### 1. References and Concepts Studied

The following resources explain the main concepts covered in Module 2.

| Resource | Concept covered |
|---|---|
| Module 2 course materials | Entities, attributes, relationships, cardinalities and database integrity |
| SQLite documentation: https://www.sqlite.org/foreignkeys.html | Foreign keys and referential integrity |
| Mermaid documentation: https://mermaid.js.org/syntax/entityRelationshipDiagram.html | Representing database relationships visually |
| Pydantic documentation: https://docs.pydantic.dev/ | Validating application data using Python models |
| SQLAlchemy documentation: https://docs.sqlalchemy.org/ | Defining database tables, relationships and constraints |

These resources explain how databases are structured, how relationships are represented, and how data integrity can be maintained.

*Study-log check: Retain the resources you actually consulted, and record one specific concept you learned from each.*

### 2. Important Concepts Researched

**Entities**

An entity is an object or concept about which a database stores information.

Examples from the maintenance database include Machine, Part, MaintenanceJob and Technician.

**Attributes**

Attributes describe the characteristics of an entity.

For example, the Machine entity has attributes such as machine_name, serial_no, site and installed.

**Primary keys**

A primary key uniquely identifies each record in a database table.

For example, machine_id can uniquely identify a machine.

**Foreign keys**

A foreign key connects records in one table to records in another table.

For example, machine_id in a MaintenanceJob table can reference the machine_id in the Machine table.

**Cardinality**

Cardinality describes the number of instances of one entity that can be associated with another entity.

The three common types are:

- One-to-one (1:1): Each machine has one nameplate.
- One-to-many (1:n): One machine can have many sensors.
- Many-to-many (m:n): One maintenance job can use many parts, and one part can be used in many maintenance jobs.

**Natural and surrogate keys**

A natural key is an identifier that already exists in real-world data, such as a machine serial number.

A surrogate key is an identifier created specifically for the database, such as an automatically generated machine_id.

**Database normalization**

Normalization helps organise data to reduce unnecessary duplication and prevent inconsistencies.

First Normal Form (1NF) requires values to be atomic in the intended relational model. Storing several part numbers as a comma-separated list in one column is an example of a design that should be replaced with a separate relationship table.

### 3. Remarkable Findings

Several important lessons can be demonstrated using the legacy maintenance database.

**Finding 1: Missing foreign keys can cause orphan records**

A maintenance job may reference a machine that does not exist in the machine table.

For example, the sample database contains a maintenance job referencing cnc-05, although that machine does not exist.

This can cause inaccurate maintenance reports.

**Finding 2: Duplicate identifiers can create inconsistent records**

The sample part table contains duplicate entries for part number P-1003.

Without a primary key or UNIQUE constraint, the database can accept multiple records with the same intended identifier.

**Finding 3: Incorrect data types can affect query results**

The original database stores unit_price as TEXT instead of a numeric data type.

This can cause comparisons to follow text ordering rather than numeric ordering.

**Finding 4: Multiple values in one column create problems**

The parts_used column can contain values such as P-1001,P-1002.

This makes it difficult to join maintenance jobs to individual parts correctly.

A junction table called job_part provides a better solution.

### 4. LLM Questions, Answers and Verification

The following are example questions based on the Module 2 learning objectives. They should be matched to the questions actually asked during study.

**Question 1: What is the difference between an entity and an attribute?**

Answer:

An entity represents something that exists independently in the database, such as a Machine. An attribute describes an entity, such as its serial number or installation date.

Verification:

Compare the explanation with the original machine table in setup.sql, where machine_name, serial_no, site and installed are columns describing a machine.

**Question 2: Why is storing multiple part numbers in one column a problem?**

Answer:

A comma-separated list makes it difficult to identify and manage the individual relationships between maintenance jobs and parts.

Verification:

The following SQL query demonstrates the problem:

```sql
SELECT j.job_id, p.description
FROM maint_job j
JOIN part p
    ON p.part_no = j.parts_used;
```

This query cannot match the entire value P-1001,P-1002 to an individual part number. Consequently, a maintenance job containing multiple parts may be excluded from the results.

**Question 3: What is the difference between a primary key and a foreign key?**

Answer:

A primary key uniquely identifies a record in its own table, while a foreign key references a key in another table to establish a relationship.

Verification:

In the corrected schema, machine_id is the primary key of Machine and is referenced by MaintenanceJob as a foreign key.

**Question 4: How can a database prevent duplicate part numbers?**

Answer:

The database can define part_no as a PRIMARY KEY or apply a UNIQUE constraint.

Verification:

The original schema allows duplicate part numbers because part_no is not declared unique. The corrected schema defines part_no as a primary key.

*For your submission, identify which of these questions you actually asked, summarize the real responses, and record how you verified them.*

### 5. Two ER Diagram Examples

**Example 1: Machine and Sensor — One-to-Many**

One machine can have multiple sensors, but each sensor belongs to one machine.

Machine (1) — (Many) Sensor

The foreign key machine_id belongs in the Sensor table.

What this example demonstrates:

A one-to-many relationship can be represented by placing the primary key of the parent entity as a foreign key in the child entity.

**Example 2: MaintenanceJob and Part — Many-to-Many**

A maintenance job can use multiple parts, and the same part can be used in multiple maintenance jobs.

MaintenanceJob — JobPart — Part

The JobPart junction table contains job_id and part_no.

What this example demonstrates:

Many-to-many relationships are implemented using a junction table. A composite primary key consisting of job_id and part_no prevents the same part from being assigned to the same job more than once.

*Add the two ER example images or redrawings you actually selected, together with their source links and why you selected them.*

### 6. Four ER Relationship Sketches

**Sketch 1: One-to-One Relationship**

Entities: Machine and Nameplate.

Relationship: Each machine has exactly one nameplate, and each nameplate belongs to one machine.

A possible implementation places machine_id in Nameplate as a UNIQUE foreign key.

**Sketch 2: One-to-Many Relationship**

Entities: Machine and Sensor.

Relationship: One machine can have multiple sensors, while each sensor belongs to one machine.

The Sensor table contains machine_id as a foreign key.

**Sketch 3: Many-to-Many Relationship**

Entities: WorkOrder and Part.

Relationship: A work order can use multiple parts, and a part can be used by multiple work orders.

A junction table, WorkOrderPart, connects the two entities.

Its composite primary key consists of work_order_id and part_no.

**Sketch 4: Maintenance Job Relationships**

Entities: Machine, Technician and MaintenanceJob.

Relationships:

- One machine can have many maintenance jobs.
- One technician can perform many maintenance jobs.
- Each maintenance job is associated with one machine and one technician.

MaintenanceJob should be represented as an entity because it has its own identity and attributes, including job_id and done_on.

### 7. SQL Demonstration of Cardinality

The following example demonstrates a one-to-many relationship between Machine and Sensor.

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE demo_machine (
    machine_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE demo_sensor (
    sensor_id INTEGER PRIMARY KEY,
    machine_id INTEGER NOT NULL,
    FOREIGN KEY (machine_id)
        REFERENCES demo_machine(machine_id)
);

INSERT INTO demo_machine
VALUES (1, 'Machine A');

INSERT INTO demo_sensor
VALUES (101, 1);

INSERT INTO demo_sensor
VALUES (102, 1);

SELECT
    machine_id,
    COUNT(*) AS number_of_sensors
FROM demo_sensor
GROUP BY machine_id;
```

Expected output:

| machine_id | number_of_sensors |
|---|---|
| 1 | 2 |

This example demonstrates that two sensor records can reference the same machine.

The foreign key ensures that each sensor references an existing machine when SQLite foreign-key enforcement is enabled.

*Run this example in a separate practice database and replace the expected output with your actual output before presenting it as evidence.*

### 8. Agreed Learning From Pod Discussion

The following are suggested discussion points to compare with what your pod actually agreed on:

1. Entities and attributes serve different purposes in database design.
2. Cardinality helps determine how tables should be connected.
3. Foreign keys help maintain relationships between records.
4. Database defects should be demonstrated through SQL queries rather than assumptions.
5. ER diagrams make database structures easier to understand before implementing changes.

**Shared ER diagram**

The shared diagram should illustrate the entities, relationships and cardinalities discussed by the pod.

Add the actual image shared with the neighbouring pod and the reason your group selected it.

**Unresolved questions or disagreements**

Record any points your pod did not fully agree on. If there were none, state that only if it accurately reflects the discussion.

### 9. Summary of Technical Learning

Module 2 covered the relationship between conceptual database design and database integrity.

The maintenance database example demonstrated how missing constraints, duplicated identifiers, incorrect data types and poorly represented relationships can create unreliable data.

The ER diagram represents the intended database structure, while SQL queries can be used to identify existing defects.

Pydantic and SQLAlchemy provide additional mechanisms for validating data and defining an improved database schema.

The central technical lesson is that a database should not only store information but also enforce rules that help keep the information consistent and reliable.