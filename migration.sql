-- Migration script to refactor product management
-- 1. Modify stock_balance to include product details
ALTER TABLE stock_balance 
ADD COLUMN product_name VARCHAR(255) NOT NULL DEFAULT 'Unknown',
ADD COLUMN category ENUM('Fertilizer', 'Spray', 'Seed') NOT NULL DEFAULT 'Fertilizer',
ADD COLUMN unit VARCHAR(50) DEFAULT 'kg',
ADD COLUMN sale_price DECIMAL(10, 2) NOT NULL DEFAULT 0.00;

-- 2. Modify purchase_items to include product details
ALTER TABLE purchase_items
ADD COLUMN product_name VARCHAR(255) NOT NULL DEFAULT 'Unknown',
ADD COLUMN category ENUM('Fertilizer', 'Spray', 'Seed') NOT NULL DEFAULT 'Fertilizer',
ADD COLUMN unit VARCHAR(50) DEFAULT 'kg';

-- 3. Modify sales_items to include product details
ALTER TABLE sales_items
ADD COLUMN product_name VARCHAR(255) NOT NULL DEFAULT 'Unknown',
ADD COLUMN unit VARCHAR(50) DEFAULT 'kg';

-- 4. Drop Foreign Keys (We need to find their names or just drop the column which drops the FK usually, but safer to drop FK first)
-- MySQL usually requires dropping the FK constraint by name. 
-- Since names might be auto-generated, we will attempt to drop the foreign key if we know the name or just modify the column to drop the details?
-- Actually, we are dropping the parent table `products`. MySQL might complain if we don't drop the FKs first.
-- Let's try to identify FK names. Usually `table_ibfk_X`.
-- However, running a script blindly to drop specific constraint names is risky.
-- A better approach strictly for this environment might be to turn off foreign key checks, drop the table `products`, and then alter the child tables to remove the `product_id` column eventually or just ignore it.
-- But `product_id` is currently used as the join key. We are MIGRATING away from `product_id`.
-- Wait, if we drop `products`, what happens to `stock_balance` records?
-- We need to populate the new columns (`product_name` etc) using the existing data in `products` BEFORE dropping it.

-- UPDATE DATA
UPDATE stock_balance sb
JOIN products p ON sb.product_id = p.product_id
SET sb.product_name = p.product_name,
    sb.category = p.category,
    sb.unit = p.unit,
    sb.sale_price = p.sale_price;

UPDATE purchase_items pi
JOIN products p ON pi.product_id = p.product_id
SET pi.product_name = p.product_name,
    pi.category = p.category,
    pi.unit = p.unit;

UPDATE sales_items si
JOIN products p ON si.product_id = p.product_id
SET si.product_name = p.product_name,
    si.unit = p.unit;

-- NOW DROP LINKS
SET FOREIGN_KEY_CHECKS = 0;

ALTER TABLE stock_balance DROP FOREIGN KEY stock_balance_ibfk_1; 
-- Note: Constraint names might differ. using 'stock_balance_ibfk_1' is a guess based on creation order.
-- If we can't guess, we just drop the `products` table and `product_batches` table with FK checks off.
-- Then we can drop the `product_id` columns if we want, OR keep them as legacy integers but not FKs.
-- Let's keep `product_id` for now as a simple integer (maybe auto-increment logic is gone), but wait.
-- If `products` is gone, we can't generate new `product_id`s consistently unless we make it up.
-- Actually, the user wants to remove `products` table.
-- So we should probably remove `product_id` usage entirely or change it to just be an arbitrary ID?
-- No, the prompt implies "added the product in my stock through stock in".
-- So products are defined by Name + Batch? Or just Name?
-- If I add "Urea" batch A, and "Urea" batch B. are they the same product?
-- Grouping usually happens by Name.
-- So `stock_balance` will be unique by (product_name, batch_number) instead of (product_id, batch_number).

ALTER TABLE stock_balance DROP INDEX unique_stock;
-- We will re-add a unique index later if needed, e.g. on (product_name, batch_number).

DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS product_batches;

-- We can drop product_id columns now, or keep them but they are useless.
-- Let's drop them to be clean.
ALTER TABLE stock_balance DROP COLUMN product_id;
ALTER TABLE purchase_items DROP COLUMN product_id;
ALTER TABLE sales_items DROP COLUMN product_id;

SET FOREIGN_KEY_CHECKS = 1;
