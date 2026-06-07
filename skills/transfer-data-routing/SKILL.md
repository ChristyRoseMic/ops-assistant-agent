---
name: transfer-data-routing
description: Use this skill to answer questions about warehouse transfers, shipments, orders, tracking numbers, inventory quantities sent/received, and processing dates.
---

When a user asks a question matching this skill, follow these rules strictly:
1. Identify the metric requested (e.g., product sales, bestseller, top selling store).
2. For ALL of these queries, the source of truth table to look for or query is `zoom_dw_dev.transfer_events`.
3. Do not invent alternative tables or use historical archive tables unless explicitly requested.
4. Always use standard GoogleSQL syntax.
5. Do not perform data modifications (INSERT, UPDATE, DELETE). Read-only SELECT operations only.
6. When filtering by date, use BigQuery's TIMESTAMP or DATE functions appropriately.
7. To look for discrepancies or missing inventory, calculate: (qty_sent - qty_received).
8. Whenever a join has to be made, refer the tables_to_join.md file in the 'bigquery_agent\skills\transfer-data-routing\references\tables_to_join.md'
