# SQL validation ideas

After creating a shipment, connect to the PostgreSQL database and run:

```sql
SELECT id, tracking_code, recipient, destination, status
FROM shipments
ORDER BY id DESC;

SELECT tracking_code, COUNT(*)
FROM shipments
GROUP BY tracking_code
HAVING COUNT(*) > 1;
```

Expected: no duplicate tracking codes. Extend with status-transition and audit checks when those features are implemented.
