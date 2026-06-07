---
  "skill_name": "query_retail_operations_and_logistics_hub",
  "description": "Enterprise master data skill linking NetSuite ERP fulfillment records, warehouse log histories, master catalog descriptions, physical kiosk locations, transit tracking arrays, and returns channels."
---

Below are the tables' schema that can be used to join and their relationship with the transfer_events table.
1.  "tables": [
    {
      "table_name": "ns_transfer_orders",
      "description": "The authoritative NetSuite ERP ledger tracking Item Fulfillments (IF), corporate routing requirements, scheduled shipment horizons, and core business unit authorizations.",
      "columns": [
        { "name": "concept_name", "type": "STRING", "description": "The brand or business unit authorizing the NetSuite order. Required." },
        { "name": "estation_name", "type": "STRING", "description": "The unique targeting retail node designation code. Required. Key Join Field." },
        { "name": "transfer_number", "type": "INTEGER", "description": "The unique systemic ERP master transaction index number. Required. Key Join Field." },
        { "name": "if_number", "type": "INTEGER", "description": "NetSuite Item Fulfillment authorization record document tracking index number. Required." },
        { "name": "tracking_number", "type": "STRING", "description": "The delivery code assigned to the outgoing corporate container payload." },
        { "name": "service_provider", "type": "STRING", "description": "The underlying contracted logistics framework handle executing transport tasks." },
        { "name": "pt_trandate", "type": "STRING", "description": "The underlying ERP document registration date string. Required." },
        { "name": "if_creation_date", "type": "STRING", "description": "The formal text string timestamp marking the exact extraction generation of the fulfillment document. Required." },
        { "name": "to_shipdate", "type": "STRING", "description": "The target text string planning timeline marking physical package handover expectations. Required." },
        { "name": "replenishment_date", "type": "STRING", "description": "The string timeline tracking scheduled inventory layout updates. Required." },
        { "name": "order_type", "type": "STRING", "description": "The systematic designation type catalog code routing this move profiles. Required." },
        { "name": "pt_lastmodifieddate", "type": "STRING", "description": "The string timestamp mapping database tracking system alterations. Required." },
        { "name": "bq_created", "type": "TIMESTAMP", "description": "Data engine platform structural landing audit stamp context reference profile. Required." }
      ]
    },
    {
      "table_name": "transfer_events",
      "description": "Logs tracking stock items dispatched from source warehouses heading toward individual automated storefront electronic stations.",
      "columns": [
        { "name": "concept_name", "type": "STRING", "description": "The brand or business unit name associated with the transfer." },
        { "name": "estation_name", "type": "STRING", "description": "The target e-fulfillment station or automated store location ID. Key Join Field." },
        { "name": "unique_id", "type": "STRING", "description": "Unique identifier for the specific row transaction." },
        { "name": "warehouse", "type": "STRING", "description": "The originating warehouse facility." },
        { "name": "transfer_number", "type": "STRING", "description": "Internal identifier for the stock transfer operation. Primary Logistics Key." },
        { "name": "warehouse_transfer_number", "type": "STRING", "description": "Warehouse manifest reference number." },
        { "name": "tracking_number", "type": "STRING", "description": "Shipping carrier tracking number. Primary Carrier Tracking Key." },
        { "name": "order_type", "type": "STRING", "description": "Classification of order (e.g., Replenishment, Return)." },
        { "name": "order_status", "type": "STRING", "description": "Current lifecycle stage (e.g., Pending, Shipped, Completed)." },
        { "name": "transaction_date", "type": "TIMESTAMP", "description": "Timestamp when the transaction was logged." },
        { "name": "order_sent_date", "type": "TIMESTAMP", "description": "Timestamp when the shipment left the origin." },
        { "name": "replenishment_date", "type": "DATE", "description": "Scheduled stock replenishment date." },
        { "name": "order_received_date", "type": "TIMESTAMP", "description": "Timestamp when the store received the items." },
        { "name": "order_completed_date", "type": "TIMESTAMP", "description": "Timestamp when the order closed." },
        { "name": "product_id", "type": "STRING", "description": "Unique master database identifier for the product. Key Catalog Key." },
        { "name": "product_sku", "type": "STRING", "description": "Stock Keeping Unit (SKU) product code." },
        { "name": "upc", "type": "STRING", "description": "Universal Product Code (barcode). Key Join Field." },
        { "name": "qty_sent", "type": "INTEGER", "description": "Quantity dispatched from origin." },
        { "name": "qty_received", "type": "INTEGER", "description": "Quantity verified and checked in at the destination." },
        { "name": "reason_code", "type": "STRING", "description": "Code explaining short-shipments or damages." },
        { "name": "updated_date", "type": "TIMESTAMP", "description": "When this record was last modified." },
        { "name": "direction", "type": "STRING", "description": "Movement direction (e.g., Inbound, Outbound)." },
        { "name": "manual_transfer", "type": "BOOLEAN", "description": "True if manually requested by a user." },
        { "name": "bq_created", "type": "TIMESTAMP", "description": "Ingestion timestamp into BigQuery." },
        { "name": "workflow_id", "type": "STRING", "description": "ID linking this transfer to an automated system workflow." },
        { "name": "session_id", "type": "STRING", "description": "Digital session ID under which action occurred." },
        { "name": "repl_notes", "type": "STRING", "description": "Internal notes regarding replenishment exceptions." },
        { "name": "return_tracking_number", "type": "STRING", "description": "Reverse-logistics tracking number for returns." }
      ]
    },
    {
      "table_name": "products",
      "description": "The master catalog containing metadata, item names, pricing, wholesale costs, and dimensions for all retail goods.",
      "columns": [
        { "name": "concept_name", "type": "STRING", "description": "The brand or business unit this product belongs to." },
        { "name": "product_id", "type": "STRING", "description": "Unique master database identifier for the product. Primary Key." },
        { "name": "product_sku", "type": "STRING", "description": "Master Stock Keeping Unit (SKU) for the item." },
        { "name": "product_upc", "type": "STRING", "description": "Primary Universal Product Code. Key Join Field." },
        { "name": "product_alternate_upcs", "type": "STRING", "description": "Alternative UPC strings." },
        { "name": "product_name", "type": "STRING", "description": "Official commercial product name." },
        { "name": "product_type", "type": "STRING", "description": "The category or type classification of the product." },
        { "name": "manufacturer", "type": "STRING", "description": "Company that manufactured the product." },
        { "name": "color", "type": "STRING", "description": "Designated color of the item." },
        { "name": "unit_per_pack", "type": "INTEGER", "description": "Items packed inside a single retail unit." },
        { "name": "weight", "type": "NUMERIC", "description": "Physical weight of the item." },
        { "name": "default_price", "type": "NUMERIC", "description": "Standard retail unit selling price." },
        { "name": "cost", "type": "NUMERIC", "description": "Wholesale or manufacturing unit cost." },
        { "name": "created", "type": "DATETIME", "description": "Datetime when product was added to catalog." },
        { "name": "size", "type": "STRING", "description": "Physical size designation (e.g., S, M, L, XL)." },
        { "name": "product_line_type", "type": "STRING", "description": "Product collection or line grouping grouping." },
        { "name": "bq_created", "type": "TIMESTAMP", "description": "Ingestion timestamp into BigQuery." },
        { "name": "deleted", "type": "TIMESTAMP", "description": "Soft-delete timestamp. If NULL, product is actively available." },
        { "name": "ns_id", "type": "STRING", "description": "Internal NetSuite item ERP ID." },
        { "name": "ns_product_type", "type": "STRING", "description": "Product type classification mapped from NetSuite." },
        { "name": "ns_updated_date", "type": "DATE", "description": "Last NetSuite sync date." },
        { "name": "ns_asmb_id", "type": "STRING", "description": "NetSuite Assembly ID for bundled items." },
        { "name": "product_alternate_skus", "type": "STRING", "description": "Alternative SKUs for item variations." }
      ]
    },
    {
      "table_name": "stores",
      "description": "Master directory mapping physical store kiosks, retail station attributes, running software parameters, and geographical locations.",
      "columns": [
        { "name": "concept_name", "type": "STRING", "description": "The brand or concept name tied to the location." },
        { "name": "estation_name", "type": "STRING", "description": "Unique identifier for the store's retail deployment / e-station. Primary Key." },
        { "name": "external_id", "type": "STRING", "description": "Alternative outside identifier used for system integration mappings." },
        { "name": "channel", "type": "STRING", "description": "Sales channel (e.g., Retail, Airport, Mall)." },
        { "name": "machine_type", "type": "STRING", "description": "The structural hardware model version of the automated kiosk." },
        { "name": "planogram", "type": "STRING", "description": "Assigned layout model tracking shelf configuration numbers." },
        { "name": "memo", "type": "STRING", "description": "Freeform notes regarding location specific features." },
        { "name": "address_line1", "type": "STRING", "description": "Physical location address line 1." },
        { "name": "address_line2", "type": "STRING", "description": "Physical location address line 2." },
        { "name": "address_line3", "type": "STRING", "description": "Physical location address line 3." },
        { "name": "city", "type": "STRING", "description": "City where store resides." },
        { "name": "state", "type": "STRING", "description": "State or region code (e.g., CA, TX)." },
        { "name": "postal_code", "type": "STRING", "description": "Zip code or postal code." },
        { "name": "country_name", "type": "STRING", "description": "Full country name." },
        { "name": "country_code", "type": "STRING", "description": "Two-letter ISO country identifier." },
        { "name": "date_commissioned", "type": "DATETIME", "description": "Datetime tracking when store was authorized." },
        { "name": "installation_date", "type": "DATETIME", "description": "Datetime when physical hardware installation completed on-site." },
        { "name": "live_date", "type": "DATETIME", "description": "Datetime when store officially activated and began processing sales." },
        { "name": "dead_date", "type": "DATETIME", "description": "Datetime tracking when store was permanently decommissioned." },
        { "name": "time_zone_id", "type": "STRING", "description": "IANA Time Zone string (e.g., America/New_York)." },
        { "name": "hardware_name", "type": "STRING", "description": "The internal equipment designation profile." },
        { "name": "software_version", "type": "STRING", "description": "Current build version of system application software." },
        { "name": "consumer_presentation", "type": "STRING", "description": "UI layout / consumer-facing theme configuration." },
        { "name": "host_sync_retry_frequency", "type": "INTEGER", "description": "Connection retry sequence rules." },
        { "name": "host_sync_interval", "type": "INTEGER", "description": "Frequency window for network background sync dumps." },
        { "name": "service_provider", "type": "STRING", "description": "Vendor handling field maintenance support." },
        { "name": "currency_code", "type": "STRING", "description": "Transactional ISO currency framework code (e.g., USD)." },
        { "name": "bq_created", "type": "TIMESTAMP", "description": "BigQuery record creation timestamp." },
        { "name": "deleted", "type": "TIMESTAMP", "description": "Soft-delete flag timestamp." },
        { "name": "ns_id", "type": "STRING", "description": "NetSuite profile system key sequence." },
        { "name": "ns_customer_id", "type": "STRING", "description": "NetSuite Master customer reference ID." },
        { "name": "ns_subsidiary_id", "type": "STRING", "description": "NetSuite corporate subsidiary group code." },
        { "name": "ns_updated_date", "type": "DATE", "description": "Last timestamp NetSuite records mirrored into data platform." },
        { "name": "ns_inventory_adjustment", "type": "STRING", "description": "Profile rules indicating special inventory paths." },
        { "name": "merchant_number", "type": "STRING", "description": "Credit card processing gateway identification merchant number." },
        { "name": "replenishment_day", "type": "STRING", "description": "Designated operational route sequence day for replenishment runs." },
        { "name": "module", "type": "STRING", "description": "Store operational layout classification tier ranking." },
        { "name": "company_name", "type": "STRING", "description": "Legal business operational corporate entity identity name." }
      ]
    },
    {
      "table_name": "shipment_tracking",
      "description": "Live courier tracking ledger logging milestones, shipping states, exceptions, and carrier receipts for warehouse-to-station dispatches.",
      "columns": [
        { "name": "concept_name", "type": "STRING", "description": "The brand or business unit name associated with the package." },
        { "name": "estation_name", "type": "STRING", "description": "The targeting station deployment location code." },
        { "name": "transfer_number", "type": "STRING", "description": "Internal identifier linking back to the origin transfer manifest. Primary Join Key." },
        { "name": "tracking_number", "type": "STRING", "description": "The courier tracking number code (e.g., FedEx, UPS). Primary Join Key." },
        { "name": "transaction_date", "type": "TIMESTAMP", "description": "The timestamp indicating when the tracking profile was created." },
        { "name": "ship_date", "type": "TIMESTAMP", "description": "The actual timestamp indicating when the courier took physical custody of the freight." },
        { "name": "status", "type": "STRING", "description": "High-level current delivery state macro label (e.g., 'In Transit', 'Delivered')." },
        { "name": "status_details", "type": "STRING", "description": "Verbose contextual information matching current courier operational logs." },
        { "name": "signer", "type": "STRING", "description": "The explicit individual name recorded upon package physical drop-off signature verification." },
        { "name": "status_date", "type": "TIMESTAMP", "description": "The datetime when the current top-level status flag was updated." },
        { "name": "delivery_date", "type": "TIMESTAMP", "description": "The exact structural timestamp indicating final delivery confirmation." },
        { "name": "events", "type": "RECORD (REPEATED)", "description": "Nested BigQuery record block tracking individual status check-ins along the transit loop." },
        { "name": "bq_created", "type": "TIMESTAMP", "description": "Record ingestion database tracking stamp." }
      ]
    },
    {
      "table_name": "wh_rma",
      "description": "Warehouse Return Merchandise Authorization (RMA) tracking ledger logs tracking stock inventory being returned from customer channels or station storefronts back to fulfillment processing centers.",
      "columns": [
        { "name": "date", "type": "DATE", "description": "The chronological calendar day the reverse RMA log entry was processed." },
        { "name": "rma", "type": "STRING", "description": "The unique master identifier code validating the return execution sequence document." },
        { "name": "upc", "type": "STRING", "description": "Universal Product Code of the returned product asset line. Key Catalog Join Key." },
        { "name": "qty", "type": "INTEGER", "description": "The absolute continuous volume unit count of products verified as returned inside this sequence line entry." },
        { "name": "ret_type", "type": "STRING", "description": "The structural processing category assigned to the return reason classification matrix." },
        { "name": "return_from", "type": "STRING", "description": "Text descriptive log marking the origin pipeline handling point executing the product reverse bounce." },
        { "name": "estation_name", "type": "STRING", "description": "The identifier matching the specific original deployment retail unit executing the return step. Key Store Join Key." },
        { "name": "tracking_number", "type": "STRING", "description": "The carrier tracking number identifying the physical package containing the returned assets. Key Courier Join Key." },
        { "name": "warehouse", "type": "STRING", "description": "The target distribution hub receiving the physical stock inventory return volume back into storage stacks." },
        { "name": "bq_created", "type": "TIMESTAMP", "description": "The internal data lake streaming row registration stamp sequence context." }
      ]
    }
  ],
  "relationships": [
    {
      "primary_table": "ns_transfer_orders",
      "foreign_table": "transfer_events",
      "condition": "SAFE_CAST(ns_transfer_orders.transfer_number AS STRING) = transfer_events.transfer_number",
      "description": "Links core systemic high-level corporate NetSuite master authorization data with physical downstream log actions recorded at processing warehouses."
    },
    {
      "primary_table": "ns_transfer_orders",
      "foreign_table": "shipment_tracking",
      "condition": "ns_transfer_orders.tracking_number = shipment_tracking.tracking_number",
      "description": "Cross-validates NetSuite order lines with down-funnel active courier shipping progress events using tracking numbers."
    },
    {
      "primary_table": "ns_transfer_orders",
      "foreign_table": "stores",
      "condition": "ns_transfer_orders.estation_name = stores.estation_name",
      "description": "Connects NetSuite orders directly to geographic target location metadata configurations."
    },
    {
      "primary_table": "transfer_events",
      "foreign_table": "products",
      "condition": "transfer_events.product_id = products.product_id",
      "description": "Maps inventory line movements directly onto master SKU details and standard unit valuation catalogs."
    },
    {
      "primary_table": "transfer_events",
      "foreign_table": "stores",
      "condition": "transfer_events.estation_name = stores.estation_name",
      "description": "Bridges transfer volumes with explicit geographic details, operational regions, and machine models."
    },
    {
      "primary_table": "transfer_events",
      "foreign_table": "shipment_tracking",
      "condition": "transfer_events.transfer_number = shipment_tracking.transfer_number AND transfer_events.tracking_number = shipment_tracking.tracking_number",
      "description": "Connects internal document logs with downstream real-world logistics updates from commercial shipping vendors."
    },
    {
      "primary_table": "wh_rma",
      "foreign_table": "products",
      "condition": "wh_rma.upc = products.product_upc",
      "description": "Connects individual returned items to master information fields like weight, default base retail valuation, or product line categorization maps."
    },
    {
      "primary_table": "wh_rma",
      "foreign_table": "stores",
      "condition": "wh_rma.estation_name = stores.estation_name",
      "description": "Bridges reverse logistical transactions directly into structural physical site data points such as operational state zones."
    }
  ]

    
2. Always apply a standard programmatic query LIMIT threshold.
3. Unless specifically querying defunct metrics, enforce state criteria filters: WHERE stores.deleted IS NULL AND stores.dead_date IS NULL AND products.deleted IS NULL.
4. CRITICAL FOR JOIN SAFETY: ns_transfer_orders.transfer_number is an INTEGER while transfer_events.transfer_number is a STRING. Always utilize SAFE_CAST(ns_transfer_orders.transfer_number AS STRING) inside the JOIN statement to avoid data type validation errors.
5. DATE STRING PARSING: The timestamp metrics inside ns_transfer_orders (like if_creation_date or to_shipdate) are stored as plain strings. Before running arithmetic date computations or applying timeline filters, parse them using functions like SAFE.PARSE_TIMESTAMP() or string-to-date casting conventions.
