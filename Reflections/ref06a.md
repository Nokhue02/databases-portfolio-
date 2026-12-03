Reflection – Module 6a: SQLite, DuckDB and Parquet

In this module, I learned that choosing a database engine depends on the type of workload rather than simply which database is faster. Initially, I expected one of them to perform better for large datasets, but the experiments helped me understand that both had their own advantages and limitations.

I created a dataset containing two million records and converted it into a Parquet file of only 2.4 MB. I also learned the importance of data consistency by verifying that both datasets had the same row count and total part price of 21,000,000 before comparing their performance.

During the benchmarking experiment, DuckDB was approximately 93.5 times faster for the dashboard query and 75.7 times faster for the monthly report. By examining the execution plans, I understood how columnar storage, column pruning and efficient aggregation contribute to DuckDB's performance. I also learned why repeated measurements and median execution times are important when conducting performance tests.

However, the boundary experiment showed that SQLite was significantly faster when performing individual inserts and lookups. This helped me understand the practical difference between OLTP and OLAP and why replacing SQLite completely with DuckDB would not be an appropriate solution.

I also encountered a CSV encoding error, which I resolved by explicitly using UTF-8 encoding. This improved my troubleshooting skills and helped me understand the importance of data compatibility between different systems.

Overall, this module taught me that database design involves balancing performance, storage efficiency, data accuracy and application requirements. In future projects, I would consider using SQLite for operational transactions and DuckDB with Parquet for analytical reporting, while implementing regular data refreshes and validation checks to maintain reliable results.Good, we've found the problem! Your CSV file contains bytes that are not valid UTF-8, which explains why DuckDB cannot read it.

