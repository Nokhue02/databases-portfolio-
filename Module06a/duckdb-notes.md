Round 1 — Build the History

I successfully extended the Module 5 dataset from 200,000 rows to 2,000,000 rows by creating ten copies of the original data using a CROSS JOIN.

Each copy had its dates shifted forward by 91 days, producing historical records covering approximately two and a half years.

My results:
- Total rows: 2,000,000
- CSV size:  10,801,002 bytes
- Earliest date: 2026-01-01
- Latest date: 2028-06-27

Changing the interval from 91 to 90 days would not affect the row count, but it would shorten the overall historical period. Using calendar months instead would produce different intervals because months have different lengths.

What I learned: I learned how to expand an existing dataset using recursive SQL and a CROSS JOIN. I also understood why using the same underlying data is important for a fair database performance comparison.

Round 2 - Convert to Parquet

Had to swap this line in prepare.py 
with csv_path.open("w", newline="") as f:
with
with csv_path.open("w", newline="", encoding="utf-8") as f:

I successfully converted the original Module 5 dataset into Parquet using DuckDB.

My results:
- SQLite rows: 2,000,000
- Parquet rows: 2,000,000
- CSV size: 10.80 MB
- Parquet size: 2.40 MB
- SQLite total part price: 21,000,000.00
- Parquet total part price: 21,000,000.00

The Parquet file was approximately 4.5 times smaller than the CSV file.

Both datasets have matching row counts and total part prices, providing evidence that the conversion preserved these important properties.

What I learned: I learned how DuckDB converts CSV data into Parquet, how columnar compression reduces storage requirements, and why verifying data consistency is important before comparing database performance.

Round 3 — SQLite vs DuckDB Performance

I compared SQLite and DuckDB using two analytical queries over 2,000,000 records.

Each query was executed five times after an initial warm-up, and the median execution time was recorded.

| Query | SQLite | DuckDB | Speedup |

| Dashboard | 3306.8 ms | 35.4 ms | 93.5× |
| Monthly | 2384.3 ms | 31.5 ms | 75.7× |

DuckDB was significantly faster for both analytical queries.

The monthly report showed a lower speedup, potentially because of the additional date processing required by `strftime()`.

I learned that repeated measurements and warm-up executions help produce more reliable performance comparisons. I also learned that database performance depends on the workload and storage format.

Round 4 — Understanding the Execution Plans

Objective: Understand why DuckDB performed faster than SQLite in the analytical benchmark.

I used `EXPLAIN ANALYZE` in DuckDB and `EXPLAIN QUERY PLAN` in SQLite to examine how both engines process an aggregation query.

DuckDB results:

- Total execution time: 0.0381 seconds (38.1 ms).
- Grouping operator: HASH_GROUP_BY.
- Output: 350 groups.
- Required columns: machine_id, site, technician, and part_price.

DuckDB uses column pruning to avoid reading unnecessary columns from the Parquet file.

SQLite results:

The execution plan displayed:

- SCAN report_history
- USE TEMP B-TREE FOR GROUP BY

This means SQLite plans to scan the table and use a temporary B-tree to group the records.

Comparison:

DuckDB benefits from column-oriented Parquet storage and hash-based aggregation, whereas SQLite uses row-oriented storage and a temporary B-tree for grouping.

These differences help explain why DuckDB performed significantly faster in Round 3.

What I learned:

I learned that `EXPLAIN QUERY PLAN` shows how SQLite plans to execute a query, while DuckDB's `EXPLAIN ANALYZE` executes the query and reports actual performance information.

I also learned how to identify table scans, column pruning, and grouping operations in execution plans.


Round 5 — The Boundary:OLTP vs OLAP

Objective: Compare SQLite and DuckDB when performing 1,000 individual INSERT operations and 1,000 record lookups.

My results:

| Operation | SQLite | DuckDB |
|---|---:|---:|
| 1,000 INSERTs | 1.8 ms | 9396.6 ms |
| 1,000 lookups | 1.9 ms | 3184.7 ms |

SQLite was approximately 5,220 times faster for inserts and 1,676 times faster for lookups in this experiment.

**Discussion:**

The results demonstrate that database performance depends on the workload. DuckDB performed better for large analytical queries in Round 3, while SQLite performed better for individual inserts and lookups in Round 5.

The insert benchmark also uses different transaction behavior, which contributes to the measured performance difference.

For Kortmann, DuckDB would be the wrong primary engine for frequent individual operational transactions. SQLite is more suitable for those tasks, while DuckDB can be used for historical reporting and analytics.

What I learned:

I learned the difference between OLTP and OLAP and why selecting a database depends on the application's requirements rather than which engine is generally faster.

Round 6
Recommendation for SQLite and DuckDB Usage

Based on my performance tests, I recommend keeping SQLite for daily operational transactions while moving historical analytical reporting to DuckDB using Parquet files.

In my dashboard benchmark, SQLite took 3306.8 ms compared with 35.4 ms for DuckDB, making DuckDB approximately 93.5 times faster.

For the monthly report, SQLite took 2384.3 ms while DuckDB took only 31.5 ms, making it approximately 75.7 times faster.

The Parquet file occupied only 2.4 MB while storing 2,000,000 records, making it efficient for historical reporting.

I recommend automatically refreshing the Parquet file every night after the shift using a scheduled export script, with row counts, total values, and refresh timestamps checked to detect missing or outdated data.

If the refresh fails or the copy becomes a day old, reports may exclude recent transactions and produce inaccurate financial results, so the system should alert the responsible team and clearly display the last successful refresh time.

I would not move frequent individual inserts and lookups to DuckDB because SQLite completed 1,000 inserts in 1.8 ms compared with DuckDB's 9396.6 ms, demonstrating that SQLite is better suited to this operational workload under the tested conditions.