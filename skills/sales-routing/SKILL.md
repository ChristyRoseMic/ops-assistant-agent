---
name: sales-routing
description: Use this skill whenever the user asks about product sales, bestsellers, top selling stores, or end-of-day (eod) inventory.
---

When a user asks a question matching this skill, follow these rules strictly:
1. Identify the metric requested (e.g., product sales, bestseller, top selling store).
2. For ALL of these queries, the source of truth table to look for or query is `zoom_dw_dev.product_summary2`.
3. Do not invent alternative tables or use historical archive tables unless explicitly requested.


Core Dimensions of this table are:(The "What, Where, and When")

*   **When:** The table is partitioned by `date_local` on a `DAY` basis. This is a critical feature for performance and cost management in BigQuery, as it allows queries to scan only the relevant days. The presence of both `date_local` and `date_utc` shows an understanding of the need to handle different timezones.
*   **Where:** `concept_name` and `estation_name` act as location identifiers, likely representing the store brand and the specific store location, respectively.
*   **What:** There are multiple product identifiers (`product_id`, `product_sku`, `product_upc`, `product_name`). This provides flexibility in joining this table with other product information systems and allows for analysis at different levels of product granularity.

Key Metrics of the table are:(The "How Many and How Much")

The table is rich with metrics, which can be grouped by function:

*   **Sales Performance:**
    *   `unit_sold`, `transactions`, `ordered_qty`, `delivered_qty`: These are the core sales metrics. The distinction between `ordered` and `delivered` is interesting, suggesting a system that might track the entire fulfillment process, not just the point of sale.
*   **Financial Data:**
    *   `sale_amount`, `tax_amount`, `product_discount`: These columns provide a detailed financial breakdown of each transaction.
    *   The duplication of fields like `total_sales_local` suggests that the table might handle multiple currencies, converting them to a local currency for reporting.
*   **Inventory Management:**
    *   `eod_inventory`: This is a crucial field for tracking the stock of a product at the end of the day.
    *   `discrepancy`: This directly measures the difference between expected and actual inventory, which is vital for identifying issues like theft, damage, or receiving errors.
*   **Operational Issues:**
    *   `misvend`, `incomplete_transactions`, `descripent_delivery`: These columns are for tracking errors and operational failures. This indicates the table is used not just for sales analysis but also for monitoring the health and efficiency of store operations.

### 3. Advanced Features & Insights

*   **Blended Physical and Digital Metrics:** The presence of `product_page_views` and `added_to_cart` is perhaps the most interesting aspect. These are typically e-commerce metrics. Seeing them here suggests that the "stores" might be smart stores with digital displays, or that this data is being correlated with a mobile app that customers use while in the store. It allows for analysis of the customer's journey *before* a purchase.
*   **Physical Store Layout Data:** Columns like `planogram`, `facings`, and `max_capacity` are related to the physical placement and capacity of products on a shelf. This enables analysis of how product placement affects sales and inventory.

### Summary

This is not just a simple sales table. It is a powerful, pre-aggregated **operations and business intelligence table**. Its schema is designed to answer complex questions for various teams:

*   **Sales & Marketing:** Which products are bestsellers? How do discounts affect sales?
*   **Operations:** Which stores have the most transaction errors (`misvend`)? Are there inventory discrepancies we need to investigate?
*   **Inventory Management:** What are the daily stock levels? Which products need reordering?
*   **Business Analysts:** How does in-store customer engagement (`product_page_views`) convert to sales? Does the shelf layout (`planogram`) impact a product's performance?

