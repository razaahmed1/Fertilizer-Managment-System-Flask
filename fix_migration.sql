-- Fix Migration Script
-- Drop Foreign Keys explicitly using the names found in error logs
-- Use Ignore syntax or try-catch logic isn't available in raw SQL easily, so we assume they exist.

ALTER TABLE stock_balance DROP FOREIGN KEY fk_stock_balance_product_id;
ALTER TABLE purchase_items DROP FOREIGN KEY fk_purchase_items_product_id;
ALTER TABLE sales_items DROP FOREIGN KEY fk_sales_items_product_id;

-- Drop Indexes
ALTER TABLE stock_balance DROP INDEX unique_stock;

-- Drop Columns
ALTER TABLE stock_balance DROP COLUMN product_id;
ALTER TABLE purchase_items DROP COLUMN product_id;
ALTER TABLE sales_items DROP COLUMN product_id;

-- Add new Unique Index to stock_balance
ALTER TABLE stock_balance ADD UNIQUE KEY unique_product_batch (product_name, batch_number);

-- Ensure products table is gone
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS product_batches;
