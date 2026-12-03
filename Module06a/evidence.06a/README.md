
# Module 06a — The Analytical Engine (DuckDB)

**Author:** Rachel Nokutenda Machiya  
**Course:** Databases  
**Institution:** Hochschule Bielefeld (HSBI)

---

## 1. Module Overview

This module investigates the differences between operational and analytical database engines using SQLite and DuckDB.

The practical activities build upon the normalized and denormalized database structures developed in Module 05.

The scenario focuses on Kortmann's reporting system, where processing large amounts of historical maintenance data affects the performance of the operational database.

The objective is to investigate whether analytical workloads can be transferred to a separate database engine without compromising data accuracy.

## 2. Table of Contents

- [Learning Goals](#3-learning-goals)
- [Task 1 — Build the History](#4-task-1--build-the-history)
- [Task 2 — Convert to Parquet](#5-task-2--convert-to-parquet)
- [Task 3 — The Race](#6-task-3--the-race)
- [Task 4 — The Plan](#7-task-4--the-plan)
- [Task 5 — The Boundary](#8-task-5--the-boundary)
- [Task 6 — Decide](#9-task-6--decide)
- [Task 7 — Homework](#10-task-7--homework)
- [Practical Evidence](#11-practical-evidence)
- [Module Files](#12-module-files)
- [Tools and Technologies](#13-tools-and-technologies)
- [Key Learning Outcomes](#14-key-learning-outcomes)
- [AI Assistance and Verification](#15-ai-assistance-and-verification)
- [Individual Reflection](#16-individual-reflection)

## 3. Learning Goals

- Understand the differences between row-oriented and column-oriented databases.
- Generate large historical datasets from existing relational databases.
- Convert relational data into Parquet format.
- Verify data consistency between different storage formats.
- Compare SQLite and DuckDB using reproducible benchmarks.
- Understand median execution times and cache effects.
- Interpret database query execution plans.
- Identify the limitations of analytical database engines.
- Distinguish between OLTP and OLAP workloads.
- Develop an appropriate data refresh and verification strategy.
- Make engineering decisions supported by experimental measurements.

## 4. Task 1 — Build the History

### 4.1 Objective

The objective of this task is to expand the dataset created in Module 05 into a larger historical dataset suitable for analytical benchmarking.

Instead of generating completely different data, the existing reporting table is reused to maintain consistency between the experiments.

### 4.2 Dataset Preparation

The original dataset contains 200,000 job-part records covering approximately 90 days.

The dataset is replicated ten times, with each copy shifted by 91 days.

| Dataset Component | Quantity |
| :--- | ---: |
| Original job-part records | 200,000 |
| Number of historical copies | 10 |
| Date shift per copy | 91 days |
| Total historical records | 2,000,000 |
| Approximate historical period | 2.5 years |
| Original CSV size | Approximately 11 MB |

The historical dataset contains two million records, allowing a meaningful comparison between operational and analytical database engines.

### 4.3 Python Implementation

The `prepare.py` script is responsible for:

- Connecting to the existing SQLite database.
- Retrieving the reporting data from Module 05.
- Creating the historical reporting table.
- Expanding the dataset across ten quarters.
- Exporting the original reporting data into CSV format.
- Checking the generated row count.

The CSV uses UTF-8 encoding to preserve special characters correctly.

### Supporting Files

- [Dataset Preparation Script](./prepare.py)
- [Study Notes](./duckdb-notes.md)

### Practical Evidence

![Task 1 — Building the History](./evidence.06a/database%206a%28round%201%29.png)

[Open Task 1 Evidence](./evidence.06a/database%206a%28round%201%29.png)

## 5. Task 2 — Convert to Parquet

### 5.1 Objective

This task investigates column-oriented storage by converting the reporting dataset into Parquet format using DuckDB.

Parquet is a file format designed for efficient storage and analytical processing of structured data.

### 5.2 Row-Oriented and Column-Oriented Storage

| Feature | SQLite | Parquet |
| :--- | :--- | :--- |
| Storage structure | Row-oriented | Column-oriented |
| Primary purpose | Operational data storage | Analytical data storage |
| Data compression | Limited by comparison | Column-based compression |
| Individual record updates | Supported | Normally requires rewriting the file |
| Large aggregations | Can be expensive | Optimized for analytical reading |
| Column selection | Row-based access | Selective column reading |

Column-oriented storage allows an analytical engine to read only the columns required by a query.

This reduces unnecessary data processing when working with large datasets.

### 5.3 Conversion Process

The `to_parquet.py` script uses DuckDB to:

1. Read the original CSV file.
2. Expand the dataset across ten quarters.
3. Convert the date values into the appropriate data type.
4. Export the historical dataset into Parquet format.
5. Calculate the resulting file size.
6. Verify the number of records.

### 5.4 Data Verification

Before comparing query performance, both datasets must contain equivalent information.

The verification process includes:

- Comparing SQLite and Parquet row counts.
- Comparing the sum of part prices.
- Checking the data types.
- Checking the historical date range.

Matching row counts alone do not prove that every value is identical. Additional aggregate checks help detect inconsistencies.

### Supporting Files

- [Parquet Conversion Script](./to_parquet.py)
- [Study Notes](./duckdb-notes.md)

### Practical Evidence

![Task 2 — Parquet Conversion](./evidence.06a/database%206a%28round%202%29.png)

[Open Task 2 Evidence](./evidence.06a/database%206a%28round%202%29.png)

## 6. Task 3 — The Race

### 6.1 Objective

The objective is to compare SQLite and DuckDB when executing analytical queries against the same historical dataset.

Two workloads are investigated:

- Machine-health dashboard query.
- Monthly maintenance cost report.

### 6.2 Dashboard Query

The dashboard query calculates maintenance costs grouped by:

- Machine identification.
- Machine location.
- Technician.

This requires processing a large proportion of the historical dataset.

### 6.3 Monthly Report

The monthly report groups historical maintenance records according to the month and machine identification.

The query calculates:

- Number of job-part records.
- Total maintenance costs.
- Monthly cost distribution across machines.

Date formatting introduces additional processing because the month must be extracted from the date values.

### 6.4 Benchmarking Method

The benchmarking procedure includes:

1. Connecting to SQLite and DuckDB.
2. Executing equivalent queries.
3. Running an initial untimed query to warm the cache.
4. Alternating between both database engines.
5. Repeating the measurements.
6. Calculating median execution times.
7. Recording the minimum and maximum execution times.
8. Calculating the performance improvement ratio.

The median reduces the influence of unusually slow or fast measurements.

### 6.5 Performance Improvement

The speedup is calculated using:

Speedup = SQLite execution time / DuckDB execution time

A higher ratio indicates a greater performance advantage for DuckDB in the measured workload.

The actual benchmark results and execution times are documented in the practical evidence and study notes.

### 6.6 Factors Affecting Performance

- Dataset size.
- Number of columns accessed.
- Cache conditions.
- Query complexity.
- Date formatting operations.
- Database storage structure.
- Hardware performance.

### Supporting Files

- [Benchmarking Script](./race.py)
- [Benchmarking Notes](./duckdb-notes.md)

### Practical Evidence

![Task 3 — SQLite vs DuckDB Benchmark](./evidence.06a/database%206a%20%28round%203%29.png)

[Open Task 3 Evidence](./evidence.06a/database%206a%20%28round%203%29.png)

## 7. Task 4 — The Plan

### 7.1 Objective

This task investigates how SQLite and DuckDB execute analytical queries.

Understanding execution plans helps explain the performance differences observed during benchmarking.

### 7.2 DuckDB Execution Plan

DuckDB uses `EXPLAIN ANALYZE` to execute a query and provide information about its physical execution plan.

Important operators include:

| Operator | Purpose |
| :--- | :--- |
| TABLE_SCAN | Reads data from the source. |
| READ_PARQUET | Accesses the Parquet file. |
| PROJECTION | Selects the required columns or expressions. |
| HASH_GROUP_BY | Groups records and calculates aggregates. |

The analytical query requires only four of the seven available columns when no date filter is used:

- machine_id
- site
- technician
- part_price

Column selection reduces unnecessary data reading.

### 7.3 SQLite Execution Plan

SQLite uses `EXPLAIN QUERY PLAN` to describe its planned database access strategy.

Important operations include:

| Operation | Meaning |
| :--- | :--- |
| SCAN | Reads records sequentially. |
| SEARCH | Retrieves records using a search strategy. |
| USING INDEX | Uses an available index. |
| USE TEMP B-TREE | Creates a temporary structure for operations such as grouping. |

### 7.4 Execution Plan Comparison

| Feature | SQLite | DuckDB |
| :--- | :--- | :--- |
| Analysis command | EXPLAIN QUERY PLAN | EXPLAIN ANALYZE |
| Execution information | Planned access strategy | Actual execution information |
| Storage access | Row-oriented | Column-oriented when reading Parquet |
| Operator timings | Not provided by this command | Provided |
| Aggregation approach | May use temporary B-tree | May use hash aggregation |

The execution plans help explain why DuckDB can perform large analytical aggregations more efficiently.

### Supporting Files

- [DuckDB Execution Plan Script](./plan.py)
- [SQLite Execution Plan Script](./sqlite_plan.py)
- [Study Notes](./duckdb-notes.md)

### Practical Evidence

![Task 4 — Execution Plan](./evidence.06a/database%206a%20%28round%204%29.png)

![Task 4 — Additional Execution Plan](./evidence.06a/database%206a%20%28round%204.1%29.png)

- [Open Task 4 Evidence](./evidence.06a/database%206a%20%28round%204%29.png)
- [Open Additional Task 4 Evidence](./evidence.06a/database%206a%20%28round%204.1%29.png)

## 8. Task 5 — The Boundary

### 8.1 Objective

This task investigates situations in which DuckDB is not the appropriate database engine.

Although DuckDB performs efficiently when processing large analytical datasets, operational workloads have different requirements.

### 8.2 Boundary Experiment

The experiment compares both database engines using:

- 1,000 individual insert operations.
- 1,000 individual record lookups.
- Primary-key-based retrieval.
- In-memory database connections.

The purpose is to investigate the cost of repeatedly executing small database operations.

### 8.3 OLTP and OLAP

| Feature | OLTP | OLAP |
| :--- | :--- | :--- |
| Full name | Online Transaction Processing | Online Analytical Processing |
| Main purpose | Operational transactions | Data analysis and reporting |
| Typical operation | Insert, update or retrieve individual records | Aggregate large datasets |
| Data access | Small numbers of records | Large numbers of records |
| Suitable engine in this experiment | SQLite | DuckDB |
| Example | Recording a sensor reading | Analysing historical sensor readings |

### 8.4 Batch Processing

Batch processing groups multiple database operations together.

The `executemany()` method can reduce the overhead associated with repeatedly executing individual SQL statements.

However, batching does not change the fundamental design of the database engine.

The transaction settings used by each engine must also be considered when interpreting the benchmark results.

### 8.5 Engineering Interpretation

The appropriate database engine depends on the workload.

SQLite is suitable for the operational workload investigated in this experiment, while DuckDB is designed for large-scale analytical processing.

The performance advantage of one engine in a particular experiment does not mean that it is superior for every database operation.

### Supporting Files

- [Boundary Benchmark Script](./boundary.py)
- [Boundary Experiment Notes](./duckdb-notes.md)

### Practical Evidence

![Task 5 — Boundary Experiment](./evidence.06a/database%206a%20%28round%205%29.png)

[Open Task 5 Evidence](./evidence.06a/database%206a%20%28round%205%29.png)

## 9. Task 6 — Decide

### 9.1 Engineering Decision

The final decision concerns which workloads should remain in SQLite and which should be transferred to DuckDB and Parquet.

| Workload | Recommended Technology |
| :--- | :--- |
| Individual sensor readings | SQLite |
| Operational database transactions | SQLite |
| Primary-key lookups | SQLite |
| Frequent record updates | SQLite |
| Historical maintenance analysis | DuckDB and Parquet |
| Monthly reporting | DuckDB and Parquet |
| Large analytical aggregations | DuckDB and Parquet |

### 9.2 Proposed System Architecture

The operational database remains responsible for recording and maintaining current information.

A separate analytical copy is created for historical reporting.

The proposed data flow is:

    Operational SQLite Database
                |
                v
       Scheduled Data Export
                |
                v
          Parquet File
                |
                v
          DuckDB Engine
                |
                v
       Reports and Dashboards

This separation reduces the need to execute expensive analytical queries directly against the operational database.

### 9.3 Data Refresh Strategy

The proposed refresh strategy involves rebuilding the analytical Parquet file after each working day.

The refresh process should:

- Retrieve updated operational data.
- Generate a new analytical copy.
- Compare record counts.
- Compare aggregate values.
- Record the refresh timestamp.
- Report unsuccessful refresh operations.

The operational database remains the authoritative source of information.

### 9.4 Consequences of Stale Data

If the analytical copy is not refreshed, reports may exclude recent maintenance activities.

This could result in:

- Incorrect maintenance cost reports.
- Missing historical records.
- Inaccurate dashboard information.
- Poor engineering and operational decisions.

A fast report is not useful if its underlying information is outdated or incorrect.

### 9.5 Recommendation Memo

The recommendation memo should address Lea Winter and Yasmin Kaya and justify the selected architecture using measured benchmark results.

It should also include the analytical file size, the refresh strategy and an explanation of which workloads should remain in SQLite.

[Study Notes and Engineering Decision](./duckdb-notes.md)

## 10. Task 7 — Homework

### 10.1 Parquet Compression

The core homework investigates the difference between Snappy and Zstandard compression.

| Compression Method | General Characteristic |
| :--- | :--- |
| Snappy | Designed for fast compression and decompression. |
| Zstandard (ZSTD) | Can achieve higher compression ratios. |

The experiment compares the file sizes produced by both compression methods.

The objective is to understand the relationship between storage requirements, compression and analytical performance.

### 10.2 Refresh Strategy

The homework also extends the recommendation memo by explaining:

- How the analytical copy is refreshed.
- Who is responsible for the refresh process.
- How unsuccessful refresh operations are detected.
- What happens when reporting data becomes outdated.

### 10.3 Optional Intense Track

The optional intense track involves developing a reproducible refresh script.

The script should support:

- Rebuilding the Parquet file.
- Comparing SQLite and Parquet row counts.
- Comparing aggregate values.
- Reporting execution time and file size.
- Detecting inconsistent results.
- Producing consistent results when executed repeatedly.

### 10.4 Optional Stretchers

Additional investigations include:

- Reading JSON data using DuckDB.
- Investigating Parquet row-group statistics.
- Comparing sorted and unsorted Parquet files.
- Comparing different compression methods.

[Homework and Study Notes](./duckdb-notes.md)

## 11. Practical Evidence

The following screenshots document the practical activities conducted during Module 06a.

| Evidence | Supporting File |
| :--- | :--- |
| Task 1 — Build the History | [View Evidence](./evidence.06a/database%206a%28round%201%29.png) |
| Task 2 — Convert to Parquet | [View Evidence](./evidence.06a/database%206a%28round%202%29.png) |
| Task 3 — Benchmarking | [View Evidence](./evidence.06a/database%206a%20%28round%203%29.png) |
| Task 4 — Execution Plan | [View Evidence](./evidence.06a/database%206a%20%28round%204%29.png) |
| Task 4 — Additional Evidence | [View Evidence](./evidence.06a/database%206a%20%28round%204.1%29.png) |
| Task 5 — Boundary Experiment | [View Evidence](./evidence.06a/database%206a%20%28round%205%29.png) |

[View Complete Evidence Folder](./evidence.06a/)

## 12. Module Files

### Python Scripts and Documentation

| File | Description |
| :--- | :--- |
| [prepare.py](./prepare.py) | Generates the historical SQLite dataset and exports the original reporting data. |
| [to_parquet.py](./to_parquet.py) | Converts and expands the CSV dataset into Parquet format. |
| [race.py](./race.py) | Compares SQLite and DuckDB analytical query performance. |
| [plan.py](./plan.py) | Investigates DuckDB execution plans. |
| [sqlite_plan.py](./sqlite_plan.py) | Investigates SQLite execution plans. |
| [boundary.py](./boundary.py) | Compares individual insert and lookup operations. |
| [duckdb-notes.md](./duckdb-notes.md) | Study notes, experimental results and engineering documentation. |
| [evidence.06a](./evidence.06a/) | Practical screenshots and supporting evidence. |
| [Evidence README](./evidence.06a/README.md) | Supporting evidence documentation. |

### Generated Data Files

| File | Description |
| :--- | :--- |
| history.db | SQLite database containing historical reporting records. |
| report_jobpart.csv | Original reporting dataset exported from Module 05. |
| report_history.parquet | Column-oriented historical dataset used for analytical queries. |

These generated data files are intended for local experimentation and can be recreated using the preparation and conversion scripts.

They are not required to be committed to the GitHub repository.

## 13. Tools and Technologies

| Tool | Purpose |
| :--- | :--- |
| SQLite | Operational relational database management. |
| DuckDB | Analytical database processing. |
| Apache Parquet | Column-oriented data storage. |
| Python | Database automation and benchmarking. |
| SQL | Database querying and aggregation. |
| CSV | Intermediate data exchange format. |
| EXPLAIN ANALYZE | DuckDB execution plan analysis. |
| EXPLAIN QUERY PLAN | SQLite access plan analysis. |
| Python statistics | Calculation of median execution times. |
| Python time | Measurement of execution times. |
| Visual Studio Code | Development and documentation. |
| GitHub | Version control and portfolio management. |
| ChatGPT | Learning support and troubleshooting. |

## 14. Key Learning Outcomes

This module demonstrates that database performance depends on the type of workload being processed.

Column-oriented storage can improve analytical query performance by reducing the amount of unnecessary data accessed.

SQLite remains suitable for many operational tasks involving individual records and frequent transactions.

DuckDB provides advantages when processing large datasets and performing analytical aggregations.

Another important learning outcome is the importance of reproducible benchmarking. Execution times should be measured repeatedly under comparable conditions rather than relying on a single measurement.

The module also highlights that data accuracy and freshness are just as important as query performance.

## 15. AI Assistance and Verification

AI tools were used as learning support for understanding database engines, interpreting Python scripts, troubleshooting errors and explaining analytical database concepts.

AI-generated explanations should be evaluated against actual query results, execution plans and benchmark measurements.

The experimental evidence and measured results provide the basis for evaluating database performance and supporting engineering decisions.

## 16. Individual Reflection

My individual reflection discusses my learning experience, the challenges encountered during the experiments and my understanding of the differences between operational and analytical database engines.

[Read Reflection 06a](../Reflections/ref06a.md)

---

## Navigation

[Previous Module — Module 05](../Module05/) |
[Main Portfolio](../README.md) |
[Next Module — Module 06b](../Module06b/)
