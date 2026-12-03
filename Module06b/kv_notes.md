Task 2: Key-Value Benchmark

Benchmark results (20,000 sessions)

| Operation | Shelve | SQLite |
|---|---|---|
| Write | 38.639 seconds | 0.065 seconds |
| Read | 0.285 seconds | 1.716 seconds |

Which would I choose for dashboard sessions?

I would choose SQLite for Kortmann's dashboard sessions because it performed much better for bulk writes in my benchmark. Although Shelve was faster for individual lookups, SQLite also supports SQL queries, constraints and transactions. Since Kortmann already uses SQLite, choosing it would avoid introducing another storage technology.

What can SQLite do that Shelve cannot easily do?

SQLite supports SQL queries that filter and aggregate data across multiple sessions. For example, it can count how many sessions used a particular city filter, whereas Shelve would require manually examining stored values.

Conclusion

The benchmark demonstrated that each technology has advantages. Shelve performed better for session lookups, while SQLite performed better for bulk inserts. I would retain SQLite because it offers useful relational features and avoids additional maintenance complexity.

