
# Module 06b — Polyglot Persistence & the Decision

**Author:** Rachel Nokutenda Machiya  
**Course:** Databases  
**Institution:** Hochschule Bielefeld (HSBI)

---

## 1. Module Overview

This module investigates how different database engines and storage structures can be used to address different application requirements.

It builds upon Module 06a, where SQLite and DuckDB were compared using large analytical workloads.

The scenario continues with Kortmann, which has four main database workloads:

- Machine and sensor data ingestion.
- Historical maintenance reporting.
- Flexible vendor metadata.
- Dashboard session management.

The objective is to select appropriate database technologies based on practical experiments, performance measurements, data structures and application requirements.

## 2. Table of Contents

- [Learning Goals](#3-learning-goals)
- [Task 1 — The Boundary](#4-task-1--the-boundary)
- [Task 2 — The Shape](#5-task-2--the-shape)
- [Task 3 — The Decision](#6-task-3--the-decision)
- [Homework — Key-Value Benchmark](#7-homework--key-value-benchmark)
- [Project Ticket](#8-project-ticket)
- [ACID, BASE and CAP](#9-acid-base-and-cap)
- [Practical Evidence](#10-practical-evidence)
- [Module Files](#11-module-files)
- [Tools and Technologies](#12-tools-and-technologies)
- [Key Learning Outcomes](#13-key-learning-outcomes)
- [AI Assistance and Verification](#14-ai-assistance-and-verification)
- [Individual Reflection](#15-individual-reflection)

## 3. Learning Goals

- Understand the concept of polyglot persistence.
- Compare embedded and server-based databases.
- Understand concurrent database access.
- Identify challenges associated with remote databases.
- Store semi-structured data using JSON in SQLite.
- Retrieve JSON values using SQL functions.
- Understand JSON expression indexes.
- Compare key-value storage with relational storage.
- Explain ACID, BASE and the CAP theorem.
- Select database technologies using experimental evidence.
- Document and defend engineering decisions.
- Identify suitable database requirements for the final project.

## 4. Task 1 — The Boundary

### 4.1 Objective

The objective of this task is to investigate the differences between a locally embedded database and a remote database server.

Previous modules primarily used SQLite, which operates directly within an application without requiring a separate database server.

This task introduces PostgreSQL as a server-based relational database.

### 4.2 Embedded and Server-Based Databases

| Feature | SQLite | PostgreSQL |
| :--- | :--- | :--- |
| Architecture | Embedded | Client-server |
| Database access | Local database file | Database server |
| Network connection | Not required for local access | Required for remote access |
| Concurrent writers | One writer at a time | Supports concurrent transactions |
| Authentication | Mainly file-level access | Database users and roles |
| Administration | Relatively simple | Requires server administration |
| Network failure | Not applicable to local access | Can interrupt remote access |

### 4.3 Database Operations

The practical activity investigates familiar SQL operations within a PostgreSQL environment.

These operations include:

- Connecting to a database server.
- Retrieving existing machine records.
- Inserting new machine records.
- Updating production values.
- Observing concurrent database access.

Although many SQL statements are similar in SQLite and PostgreSQL, differences exist in database configuration, data definition and transaction management.

### 4.4 Concurrent Database Access

Concurrency occurs when multiple users or applications access a database at the same time.

When two transactions attempt to update the same record, the database must coordinate the operations to maintain consistency.

Important concepts include:

- Database transactions.
- Row-level locking.
- Transaction isolation.
- Conflicting write operations.
- Lost updates.

PostgreSQL supports concurrent transactions, but conflicting updates to the same row may still require one transaction to wait.

### 4.5 Server Failure

A remote database introduces additional failure conditions that do not normally occur when accessing a local SQLite database.

These include:

- Network connection failure.
- Database server unavailability.
- Authentication problems.
- Communication delays.
- Server maintenance interruptions.

The main advantage of a database server is shared access, while the additional cost is greater operational complexity.

### 4.6 Engineering Observations

| Observation | Explanation |
| :--- | :--- |
| Easier | Multiple users can access a centrally managed database. |
| Harder | Connections, credentials and server availability must be managed. |
| Additional failure mode | A network or server failure can interrupt access for all remote clients. |

The actual concurrency observations and experimental results should be supported by the recorded practical evidence.

## 5. Task 2 — The Shape

### 5.1 Objective

This task investigates different ways of storing information when a traditional fixed relational structure is not always suitable.

The two main workloads are:

- Vendor metadata with changing attributes.
- Dashboard session information accessed through individual keys.

These workloads require different storage approaches.

### 5.2 Relational, Document and Key-Value Storage

| Storage Model | Description | Example |
| :--- | :--- | :--- |
| Relational | Information organised into tables and relationships. | Machine maintenance records |
| Document | Information stored in flexible structured documents. | Vendor metadata |
| Key-value | Information retrieved using a unique key. | Dashboard sessions |

Polyglot persistence involves selecting different storage approaches according to the requirements of each workload.

### 5.3 JSON Storage in SQLite

JSON allows information with different attributes to be stored without creating a separate database column for every possible attribute.

Examples of vendor metadata include:

- Manufacturer.
- Firmware version.
- Calibration date.
- Nozzle diameter.
- Additional vendor-specific information.

Different machines may contain different metadata fields.

A JSON column allows these differences to be represented without repeatedly modifying the relational table structure.

### 5.4 JSON Validation

The database uses a constraint to ensure that the metadata contains valid JSON.

```sql
CHECK (json_valid(meta))
```

This constraint prevents incorrectly formatted JSON from being accepted.

However, valid JSON does not automatically guarantee that every required attribute exists or has the correct data type.

### 5.5 JSON Functions

| Function or Operator | Purpose |
| :--- | :--- |
| json_valid() | Checks whether a value contains valid JSON. |
| json_extract() | Retrieves a value from a specified JSON path. |
| json_each() | Converts JSON elements into queryable rows. |
| ->> | Extracts a scalar value from a JSON document. |

Example:

```sql
SELECT name, json_extract(meta, '$.vendor')
FROM device;
```

This query retrieves the vendor associated with each device.

### 5.6 JSON Expression Indexes

An expression index can improve the performance of queries that repeatedly access a particular JSON attribute.

```sql
CREATE INDEX ix_device_vendor
ON device(json_extract(meta, '$.vendor'));
```

The index is created using the expression that extracts the vendor attribute.

### 5.7 Query Execution Plan Comparison

Two different expressions can retrieve the same information but produce different execution plans.

**Query 1 — Matching the indexed expression**

```sql
EXPLAIN QUERY PLAN
SELECT name
FROM device
WHERE json_extract(meta, '$.vendor') = 'Fanuc';
```

Expected execution strategy:

```text
SEARCH device USING INDEX ix_device_vendor
```

**Query 2 — Using the shorthand operator**

```sql
EXPLAIN QUERY PLAN
SELECT name
FROM device
WHERE meta ->> 'vendor' = 'Fanuc';
```

Expected execution strategy:

```text
SCAN device
```

The second query does not use the expression index because its expression does not match the expression used when creating the index.

This demonstrates that obtaining the correct query result does not necessarily mean that the query is efficient.

### 5.8 Advantages and Limitations of JSON

| Advantages | Limitations |
| :--- | :--- |
| Flexible metadata structure | Limited column-level type enforcement |
| Fewer schema migrations | More complex validation |
| Supports optional attributes | JSON-based joins may be less straightforward |
| Can remain inside a relational database | Expression indexes require matching expressions |

Flexible storage does not eliminate the need for database design.

### Supporting Files

- [JSON Benchmark Script](./json_bench.py)
- [Engineering Decision Record](./decision-record.md)
- [Practical Evidence](./evidence06b/)

## 6. Task 3 — The Decision

### 6.1 Objective

The objective of this task is to develop an engineering decision record that recommends suitable database technologies for Kortmann.

Each recommendation must be supported by measurements or observations from the practical activities.

### 6.2 Workload Analysis

| Workload | Candidate Technology | Reason |
| :--- | :--- | :--- |
| Historical reporting | DuckDB and Parquet | Efficient analytical processing of large datasets |
| Machine and sensor ingestion | SQLite | Transactional storage and data integrity |
| Flexible vendor metadata | SQLite with JSON | Flexible attributes within a relational database |
| Dashboard sessions | SQLite or Python shelve | Efficient retrieval using unique keys |
| Concurrent remote users | PostgreSQL | Shared access and concurrent transactions |

The final selections and supporting measurements are documented in the decision record.

### 6.3 Engineering Trade-Offs

Every database technology introduces advantages and limitations.

The decision must consider:

- Query performance.
- Data integrity.
- Storage requirements.
- Concurrent access.
- Data freshness.
- System reliability.
- Maintenance complexity.
- Reproducibility.

Selecting a database solely because it performs well in one benchmark may create problems in other workloads.

### 6.4 Proposed Architecture

    Kortmann Database System
                |
                |
        Operational SQLite
                |
       ---------------------
       |                   |
    Sensor Data       Vendor Metadata
                          (JSON)
                |
        Scheduled Export
                |
          Parquet File
                |
             DuckDB
                |
       Historical Reports

Dashboard session information is evaluated separately using the key-value benchmark.

PostgreSQL remains a possible option when shared remote access becomes an application requirement.

### 6.5 Decision Record and Defence

The decision record considers the following questions:

- Which database technology is suitable for each workload?
- What experimental evidence supports the selection?
- What limitations are accepted?
- Who maintains duplicated information?
- What happens when information becomes outdated?
- What happens when multiple users write concurrently?
- Which database would be selected if only one engine were permitted?

The final recommendation should be based on the recorded experimental results rather than personal preference.

[Read the Complete Engineering Decision Record](./decision-record.md)

## 7. Homework — Key-Value Benchmark

### 7.1 Objective

The objective of the homework is to compare Python's shelve module with SQLite when storing and retrieving dashboard session information.

A dashboard session may contain:

- Session identification.
- User identification.
- Selected dashboard filters.
- Application preferences.

This information is commonly accessed using a unique session key.

### 7.2 Key-Value Storage

A key-value store associates a unique identifier with a corresponding value.

Example:

| Key | Value |
| :--- | :--- |
| session-1 | user-1:filter=city:1 |
| session-2 | user-2:filter=city:2 |
| session-3 | user-3:filter=city:3 |

The application retrieves the stored value using its associated key.

### 7.3 Benchmark Method

The experiment compares:

- 20,000 write operations using shelve.
- 20,000 read operations using shelve.
- 20,000 write operations using SQLite.
- 20,000 read operations using SQLite.

Python's timing functions are used to measure execution times.

The four measured results are recorded in the key-value study notes.

### 7.4 Technology Comparison

| Feature | Python shelve | SQLite |
| :--- | :--- | :--- |
| Storage approach | Key-value | Relational |
| Direct key lookup | Supported | Supported |
| SQL queries | Not supported | Supported |
| Aggregation queries | Requires application logic | Supported |
| Relational constraints | Not supported directly | Supported |
| Storage backend | Platform-dependent | SQLite database |
| Application complexity | Simple for basic key-value access | Supports more complex requirements |

### 7.5 Interpretation

A key-value store may be sufficient when an application only needs to retrieve information using a unique identifier.

SQLite provides additional capabilities when the application requires structured queries, aggregation, constraints or relationships between records.

The benchmark results should be interpreted alongside these functional requirements.

The measured execution times may also depend on transaction handling, batching and the platform-specific storage backend.

### Supporting Files

- [Key-Value Comparison Script](./kv_compare.py)
- [Key-Value Benchmark Notes](./kv_notes.md)
- [Engineering Decision Record](./decision-record.md)

## 8. Project Ticket

The project ticket introduces the requirements for the final database project.

Rather than selecting a technology first, the project begins by identifying a person, a problem and a question that the database must answer.

The project ticket includes:

| Component | Description |
| :--- | :--- |
| Person | The stakeholder or user experiencing the problem. |
| Problem | The decision that requires reliable information. |
| First query | The main question the database must answer. |
| Data source | The origin of the information or its reproducible generation method. |

This approach ensures that database design is guided by practical application requirements.

[Read the Project Ticket](./project-ticket.md)

## 9. ACID, BASE and CAP

### 9.1 ACID

ACID describes important guarantees provided by database transactions.

| Property | Meaning |
| :--- | :--- |
| Atomicity | A transaction is completed entirely or not at all. |
| Consistency | A transaction preserves defined database rules. |
| Isolation | Concurrent transactions are appropriately separated. |
| Durability | Committed information survives failures within the system's guarantees. |

SQLite and PostgreSQL support ACID transactions.

### 9.2 BASE

BASE describes an approach used by some distributed systems that prioritise availability and accept temporary inconsistency.

| Property | Meaning |
| :--- | :--- |
| Basically Available | The system aims to remain available. |
| Soft State | System state may change as updates propagate. |
| Eventually Consistent | Distributed copies converge when updates stop and communication is restored. |

BASE involves accepting particular consistency trade-offs to support distributed operation.

### 9.3 CAP Theorem

The CAP theorem describes a limitation of distributed data systems during network partitions.

| Property | Meaning |
| :--- | :--- |
| Consistency | Clients observe a consistent view of the data. |
| Availability | Requests to functioning nodes receive responses. |
| Partition Tolerance | The system accounts for interrupted communication between nodes. |

During a network partition, a distributed system cannot guarantee both strong consistency and availability.

It must either reject or delay some requests to preserve consistency, or continue responding while accepting possible inconsistency.

### 9.4 ACID and BASE Comparison

| ACID | BASE |
| :--- | :--- |
| Focuses on transaction guarantees. | Focuses on distributed availability trade-offs. |
| Preserves defined database constraints. | May accept temporarily inconsistent replicas. |
| Suitable for many transactional workloads. | Suitable for some distributed workloads. |

ACID and BASE describe different system properties and are not necessarily mutually exclusive.

### 9.5 Local-First Database Design

A local-first database architecture can reduce dependence on network connectivity and external infrastructure.

However, applications requiring shared remote access may benefit from a server-based database.

The appropriate architecture depends on the application's actual requirements.

## 10. Practical Evidence

The following screenshots provide supporting evidence for the practical activities completed during Module 06b.

### Evidence 1

![Module 06b Evidence 1](./evidence06b/database6b.png)

### Evidence 2

![Module 06b Evidence 2](./evidence06b/database6b.1.png)

### Evidence 3

![Module 06b Evidence 3](./evidence06b/database6b.2.png)

### Evidence 4

![Module 06b Evidence 4](./evidence06b/database6b.30.png)

### Evidence 5

![Module 06b Evidence 5](./evidence06b/database6b30.1.png)

### Evidence 6

![Module 06b Evidence 6](./evidence06b/database6b30.2.png)

### Evidence 7

![Module 06b Evidence 7](./evidence06b/database6b30.3.png)

### Evidence 8

![Module 06b Evidence 8](./evidence06b/database6b30.4.png)

### Evidence Index

| Evidence | Supporting File |
| :--- | :--- |
| Evidence 1 | [View Screenshot](./evidence06b/database6b.png) |
| Evidence 2 | [View Screenshot](./evidence06b/database6b.1.png) |
| Evidence 3 | [View Screenshot](./evidence06b/database6b.2.png) |
| Evidence 4 | [View Screenshot](./evidence06b/database6b.30.png) |
| Evidence 5 | [View Screenshot](./evidence06b/database6b30.1.png) |
| Evidence 6 | [View Screenshot](./evidence06b/database6b30.2.png) |
| Evidence 7 | [View Screenshot](./evidence06b/database6b30.3.png) |
| Evidence 8 | [View Screenshot](./evidence06b/database6b30.4.png) |

[View Complete Evidence Folder](./evidence06b/)

## 11. Module Files

### Python Scripts and Documentation

| File | Description |
| :--- | :--- |
| [json_bench.py](./json_bench.py) | Investigates JSON storage, extraction and expression indexes. |
| [kv_compare.py](./kv_compare.py) | Compares key-value storage using shelve and SQLite. |
| [kv_notes.md](./kv_notes.md) | Documents key-value experiments and benchmark results. |
| [decision-record.md](./decision-record.md) | Documents database technology selections and engineering decisions. |
| [project-ticket.md](./project-ticket.md) | Defines the initial requirements for the final project. |
| [evidence06b](./evidence06b/) | Contains practical screenshots. |
| [Evidence README](./evidence06b/README.md) | Supporting evidence documentation. |

### Generated Database Files

| File | Description |
| :--- | :--- |
| polyglot.db | SQLite database containing JSON-based device metadata. |
| sessions | Local key-value storage generated by Python shelve. |
| sessions.db | SQLite database used for the session benchmark. |

These generated files support local experimentation and can be recreated using the Python scripts.

## 12. Tools and Technologies

| Tool | Purpose |
| :--- | :--- |
| SQLite | Embedded relational database management. |
| PostgreSQL | Server-based relational database management. |
| DuckDB | Analytical database processing. |
| Parquet | Column-oriented analytical storage. |
| Python | Database experiments and automation. |
| Python shelve | Persistent key-value storage. |
| JSON | Flexible structured metadata representation. |
| SQL | Database operations and queries. |
| pgweb | Browser-based PostgreSQL access. |
| EXPLAIN QUERY PLAN | Database access plan analysis. |
| Python time | Performance measurement. |
| Visual Studio Code | Development and documentation. |
| GitHub | Version control and portfolio management. |
| ChatGPT | Learning support and troubleshooting. |

## 13. Key Learning Outcomes

This module demonstrates that different database workloads require different storage approaches.

Relational databases are useful when information has defined relationships and requires transaction guarantees.

JSON provides flexibility when information contains attributes that may change over time.

Key-value storage is suitable for applications that primarily retrieve information using unique identifiers.

Another important learning outcome is that different SQL expressions can produce the same result while using different execution strategies.

The module also highlights the additional complexity introduced by remote database servers, including network failures, concurrent access and server administration.

Database selection should therefore be supported by experimental measurements, application requirements and clearly documented engineering decisions.

## 14. AI Assistance and Verification

AI tools were used as learning support for understanding database concepts, interpreting SQL queries, explaining Python scripts and troubleshooting technical problems.

AI-generated explanations should be verified against actual database behaviour, query execution plans and experimental results.

The engineering decisions documented in this module should be supported by practical evidence rather than relying solely on AI-generated recommendations.

## 15. Individual Reflection

My individual reflection discusses my learning experience during Module 06b, the challenges encountered and my understanding of selecting suitable database technologies for different workloads.

[Read Reflection 06b](../Reflections/ref06b.md)

---

## Navigation

[Previous Module — Module 06a](../Module06a/) |
[Main Portfolio](../README.md)
