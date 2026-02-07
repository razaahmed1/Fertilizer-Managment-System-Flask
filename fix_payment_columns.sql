-- Clean up existing data to align with new Enum
UPDATE purchase_invoices SET payment_status = 'Cleared' WHERE payment_status = 'Paid';
UPDATE purchase_invoices SET payment_status = 'Installment' WHERE payment_status = 'Partial';

-- Modify ENUM
ALTER TABLE purchase_invoices
MODIFY COLUMN payment_status ENUM('Pending', 'Cleared', 'Installment') DEFAULT 'Pending';

-- Add missing columns
ALTER TABLE purchase_invoices
ADD COLUMN amount_paid DECIMAL(10, 2) DEFAULT 0.00,
ADD COLUMN balance_amount DECIMAL(10, 2) DEFAULT 0.00;
