Module 6b — Reflection: Polyglot Persistence
In this module, I learned that choosing a database depends on the type of workload and the requirements of the application. Not every database is suitable for every operation, and database decisions should be supported by experimental evidence rather than assumptions.

In Task 1, I learned the difference between embedded and server-based databases. Using PostgreSQL, I accessed the same database through two browsers and observed the production count increase from 30 to 32. I learned how row-level locking helps manage concurrent updates, although I did not directly observe a writer waiting. Through an exercise we did as a class l also understood that remote databases introduce additional risks, such as network problems and server downtime. 

In Task 2, I learned how JSON allows SQLite to store flexible metadata without requiring frequent schema migrations. I found it interesting that two queries returning the same information could have different execution plans. The json_extract() expression used the index, while the ->> expression resulted in a full table scan.

The key-value benchmark taught me that performance depends on the operation being performed. SQLite completed the bulk writes in 0.065 seconds, compared to 38.639 seconds for Shelve. However, Shelve was faster at retrieving data, taking 0.285 seconds compared to SQLite's 1.716 seconds. I also learned that the way a benchmark is designed can influence its results.

Finally, I learned how to make database decisions by considering performance, reliability, flexibility and maintenance costs. For Kortmann, I would retain SQLite for operational workloads and use DuckDB with Parquet for historical reporting.

Overall, this module helped me understand that database engineering is not simply about knowing different database technologies but about understanding their strengths, limitations and trade-offs, and using evidence to justify decisions.