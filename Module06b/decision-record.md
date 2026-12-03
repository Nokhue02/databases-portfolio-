Module 06b — Task 3: Database Decision Record

Company: Kortmann

Decision: Choosing suitable database engines for different workloads.

| Workload | Engine | Why | Evidence | Cost accepted | What breaks if stale/missing? |
|---|---|---|---|---|---|
| Month-end reporting | DuckDB + Parquet | Faster analytical queries over historical data | Module 6a: SQLite 3306.8 ms vs DuckDB 35.4 ms (~93× faster), 2 million rows | Nightly export; reports may be one day behind | Reports become outdated if the export fails |
| Sensor/job ingest | SQLite | Reliable local storage, constraints and idempotent writes | Module 4: UPSERT executed twice without increasing the five-row count | Limited concurrent writing | Missing readings affect monitoring and alarms |
| Vendor metadata | SQLite + JSON | Flexible attributes without repeated schema migrations | Module 6b: `json_extract()` used `ix_device_vendor`; `->>` caused a table scan | JSON fields require careful validation and indexing | Missing metadata affects maintenance and calibration decisions |
| Dashboard sessions | SQLite | Efficient bulk writes and relational querying without another engine | Module 6b: SQLite writes 0.065 s vs Shelve 38.639 s; Shelve reads 0.285 s vs SQLite 1.716 s | Slower lookups in this benchmark | Users may lose their saved filters or session state |

If Kortmann could use only one engine, which would it be?

I would choose SQLite because it supports reliable local machine ingest, JSON metadata and dashboard sessions without requiring a separate database server. However, month-end reporting would become the main performance bottleneck. Our Module 6a benchmark showed that DuckDB with Parquet was approximately 93 times faster than SQLite for the dashboard analytical workload.

Conclusion

Kortmann should use SQLite for operational workloads and DuckDB with Parquet for historical reporting. This approach balances reliability, performance and maintenance complexity.

Task 1 — Concurrency Experiment

I connected to the shared PostgreSQL database using two browser sessions. The initial `parts_produced` value for machine 1 was 30, and the final value was 32. This is consistent with two successful increments, assuming no other users updated the record during the experiment.

One observed update affected one row and completed in 7 milliseconds. I did not directly observe a transaction waiting for a lock. The experiment demonstrated that multiple clients can access and update shared data. PostgreSQL uses row-level locking to coordinate conflicting updates.