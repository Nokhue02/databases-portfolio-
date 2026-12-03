
import sqlite3
from pathlib import Path

here = Path(__file__).parent

conn = sqlite3.connect(here / "history.db")

query = """
EXPLAIN QUERY PLAN
SELECT machine_id, site, technician,
       SUM(part_price) AS cost
FROM report_history
WHERE done_on >= '2026-01-01'
GROUP BY machine_id, site, technician
"""

for row in conn.execute(query):
    print(row)

conn.close()
