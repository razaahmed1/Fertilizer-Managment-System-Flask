-- Quick Update Queries for Pakistani Names
-- Simple and direct queries to update existing data

USE fertilizer_management;

-- ==================== UPDATE COMPANIES ====================

-- Update companies with Indian cities to Pakistani cities
UPDATE companies SET city = 'Lahore' WHERE city = 'Mumbai';
UPDATE companies SET city = 'Karachi' WHERE city = 'Delhi';
UPDATE companies SET city = 'Islamabad' WHERE city = 'Bangalore';
UPDATE companies SET city = 'Faisalabad' WHERE city = 'Chennai';
UPDATE companies SET city = 'Rawalpindi' WHERE city = 'Kolkata';
UPDATE companies SET city = 'Multan' WHERE city = 'Hyderabad';
UPDATE companies SET city = 'Gujranwala' WHERE city = 'Pune';

-- Update company contact persons (Indian to Pakistani names)
UPDATE companies SET contact_person = 'Ahmed Ali' WHERE contact_person = 'John Smith';
UPDATE companies SET contact_person = 'Fatima Khan' WHERE contact_person = 'Mary Johnson';
UPDATE companies SET contact_person = 'Hassan Malik' WHERE contact_person = 'David Brown';
UPDATE companies SET contact_person = 'Ahmed Ali' WHERE contact_person = 'Rajesh Kumar';
UPDATE companies SET contact_person = 'Fatima Khan' WHERE contact_person = 'Priya Sharma';
UPDATE companies SET contact_person = 'Hassan Malik' WHERE contact_person = 'Amit Patel';

-- Update phone numbers to Pakistani format (if they start with 98 or 91)
UPDATE companies SET phone = '03001234567' WHERE phone = '9876543210';
UPDATE companies SET phone = '03001234568' WHERE phone = '9876543211';
UPDATE companies SET phone = '03001234569' WHERE phone = '9876543212';

-- ==================== UPDATE SHOPS ====================

-- Update shops with Indian cities to Pakistani cities
UPDATE shops SET city = 'Lahore' WHERE city = 'Mumbai';
UPDATE shops SET city = 'Karachi' WHERE city = 'Delhi';
UPDATE shops SET city = 'Faisalabad' WHERE city = 'Bangalore';
UPDATE shops SET city = 'Rawalpindi' WHERE city = 'Chennai';
UPDATE shops SET city = 'Multan' WHERE city = 'Kolkata';
UPDATE shops SET city = 'Gujranwala' WHERE city = 'Hyderabad';
UPDATE shops SET city = 'Sialkot' WHERE city = 'Pune';

-- Update shop owner names (Indian to Pakistani names)
UPDATE shops SET owner_name = 'Muhammad Asif' WHERE owner_name = 'Rajesh Kumar';
UPDATE shops SET owner_name = 'Ayesha Bibi' WHERE owner_name = 'Priya Sharma';
UPDATE shops SET owner_name = 'Zain Abbas' WHERE owner_name = 'Amit Patel';

-- Update shop phone numbers to Pakistani format
UPDATE shops SET phone = '03001234570' WHERE phone = '9876543301';
UPDATE shops SET phone = '03001234571' WHERE phone = '9876543302';
UPDATE shops SET phone = '03001234572' WHERE phone = '9876543303';

-- ==================== UPDATE PRODUCTS ====================

-- Update product names if they contain Indian references
UPDATE products SET product_name = REPLACE(product_name, 'India', 'Pakistan') WHERE product_name LIKE '%India%';
UPDATE products SET description = REPLACE(description, 'India', 'Pakistan') WHERE description LIKE '%India%';

-- ==================== VERIFICATION QUERIES ====================

-- View all companies
SELECT 'Companies' as Table_Name, company_id as ID, company_name as Name, contact_person as Contact, city, phone 
FROM companies
UNION ALL
SELECT 'Shops' as Table_Name, shop_id as ID, shop_name as Name, owner_name as Contact, city, phone 
FROM shops
ORDER BY Table_Name, ID;

