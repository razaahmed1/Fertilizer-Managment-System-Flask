ALTER TABLE purchase_invoices
ADD COLUMN payment_status ENUM('Pending', 'Cleared', 'Installment') DEFAULT 'Pending',
ADD COLUMN amount_paid DECIMAL(10, 2) DEFAULT 0.00,
ADD COLUMN balance_amount DECIMAL(10, 2) DEFAULT 0.00;
