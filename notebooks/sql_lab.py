import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute(
    "CREATE TABLE orders (order_id INTEGER, customer_id TEXT, order_date TEXT)"
)
conn.executemany(
    "INSERT INTO orders VALUES (?, ?, ?)",
    [
        (1, "A", "2026-01-05"),
        (2, "A", "2026-03-10"),
        (3, "A", "2026-02-01"),
        (4, "B", "2026-01-20"),
        (5, "B", "2026-01-15"),
        (6, "C", "2026-04-02"),
    ],
)

query = """
SELECT customer_id, order_id, order_date
FROM (
    SELECT customer_id, order_id, order_date,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
    FROM orders
) AS t
WHERE rn = 1;
"""

for row in conn.execute(query):
    print(row)
