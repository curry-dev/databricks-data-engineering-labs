-- Replace dev.bronze.orders with your actual source table.
CREATE OR REFRESH MATERIALIZED VIEW valid_orders (
  CONSTRAINT valid_order EXPECT (order_id IS NOT NULL) ON VIOLATION DROP ROW
) AS SELECT * FROM dev.bronze.orders;
