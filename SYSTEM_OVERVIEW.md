# System Overview - How It Works

## System Architecture

This is a **web-based management system** built with Flask (Python) and MySQL database. It helps authorized dealers manage their fertilizer, pesticide, and seed business.

## Core Workflow

### 1. Initial Setup Phase

**Add Companies (Suppliers)**
- These are manufacturing companies you purchase from
- Store: Company name, contact person, phone, email, address
- Example: "Agro Chemicals Ltd", "Green Seeds Corp"

**Add Products**
- Define your product catalog
- Categories: Fertilizer, Spray, Seed
- Set purchase price and sale price
- Example: "NPK 19-19-19" (Fertilizer), "Insecticide Spray"

**Add Shops (Customers)**
- These are retail agro shops you sell to
- Store: Shop name, owner name, contact details, location
- Example: "Green Agro Store", "Farm Fresh Supplies"

### 2. Purchase Process (Stock In)

**How it works:**
1. You purchase products from a manufacturing company
2. Go to **Stock → Stock In**
3. Select the company
4. Add products with:
   - Batch number (important for tracking)
   - Quantity purchased
   - Unit price
   - Expiry date (if applicable)
5. System automatically:
   - Generates purchase invoice number (PUR000001, PUR000002...)
   - Updates stock balance
   - Records purchase details
   - Links products to batches

**Example:**
- Company: Agro Chemicals Ltd
- Product: NPK 19-19-19
- Batch: BATCH001
- Quantity: 100 kg
- Price: ₹150/kg
- Expiry: 2025-12-31

### 3. Sales Process (Stock Out)

**How it works:**
1. A shop wants to buy products
2. Go to **Stock → Stock Out**
3. Select the shop
4. Choose products from available stock
5. System shows:
   - Available quantity for each batch
   - Current sale price
6. Add quantities to sell
7. System automatically:
   - Checks stock availability
   - Generates sale invoice number (SAL000001, SAL000002...)
   - Updates stock balance (reduces quantity)
   - Records sale details
   - Sets payment status (Cash = Paid, Credit = Pending)

**Example:**
- Shop: Green Agro Store
- Product: NPK 19-19-19 (Batch: BATCH001)
- Quantity: 50 kg
- Sale Price: ₹180/kg
- Payment: Cash

### 4. Stock Management

**Real-time Tracking:**
- System maintains real-time stock balance
- Tracks by product and batch number
- Shows:
  - Quantity In (purchases)
  - Quantity Out (sales)
  - Current Balance
  - Expiry dates
  - Status (Valid/Expired/Expiring Soon)

**Low Stock Alerts:**
- Dashboard shows products with balance < 10 units
- Helps you know when to reorder

### 5. Invoice Management

**Purchase Invoices:**
- Automatically generated when you do Stock In
- Contains: Company details, products, quantities, prices
- Tracks payment status (Paid/Pending/Partial)

**Sale Invoices:**
- Automatically generated when you do Stock Out
- Contains: Shop details, products, quantities, prices
- Supports Cash and Credit sales
- Tracks payment status

### 6. Reports & Analytics

**Stock Report:**
- View all products with current stock
- See expiry dates and status
- Identify low stock items
- Check expired products

**Profit & Loss Report:**
- Compare total sales vs total purchases
- Calculate net profit/loss
- Filter by date range
- View sales by category

**Company-wise Purchases:**
- See all purchases from a specific company
- Track total amount purchased
- View purchase history

**Shop-wise Sales:**
- See all sales to a specific shop
- Track total amount sold
- View sales history

## Key Features

### Batch Number Tracking
- Every product purchase has a batch number
- Helps track:
  - Product origin
  - Expiry dates
  - Quality control
  - Recall management

### Expiry Date Management
- Track expiry dates for products
- System alerts for:
  - Expired products
  - Products expiring soon (within 30 days)
- Prevents selling expired products

### Stock Validation
- System prevents selling more than available stock
- Checks stock before creating sale invoice
- Shows available quantity in real-time

### Automatic Calculations
- Invoice totals calculated automatically
- Profit margins shown for each product
- Stock balance updated in real-time

## Database Structure

**Main Tables:**
1. `companies` - Your suppliers
2. `products` - Product catalog
3. `shops` - Your customers
4. `purchase_invoices` - Purchase records
5. `purchase_items` - Purchase line items
6. `sales_invoices` - Sales records
7. `sales_items` - Sales line items
8. `stock_balance` - Current stock levels
9. `product_batches` - Batch tracking

## Business Logic

### Stock Flow
```
Company → [Purchase] → Dealer → [Sale] → Shop
         (Stock In)              (Stock Out)
```

### Invoice Numbering
- Purchase: PUR000001, PUR000002...
- Sales: SAL000001, SAL000002...

### Payment Types
- **Cash**: Payment received immediately (Status: Paid)
- **Credit**: Payment pending (Status: Pending)

### Stock Updates
- **Stock In**: Balance increases
- **Stock Out**: Balance decreases
- System validates availability before allowing sale

## User Interface

**Dashboard:**
- Overview statistics
- Low stock alerts
- Recent sales

**Navigation:**
- Sidebar menu for easy access
- Color-coded status badges
- Responsive design (works on mobile/tablet)

**Forms:**
- User-friendly input forms
- Validation and error messages
- Auto-fill features

## Security Features

- Input validation
- SQL injection protection (parameterized queries)
- Stock availability checks
- Data integrity through foreign keys

## Benefits

✅ **Efficient Inventory Management**
- Real-time stock tracking
- Batch and expiry management
- Low stock alerts

✅ **Accurate Financial Tracking**
- Automatic invoice generation
- Profit/loss calculations
- Payment status tracking

✅ **Better Customer Relations**
- Shop-wise sales tracking
- Credit management
- Purchase history

✅ **Supplier Management**
- Company-wise purchase tracking
- Purchase history
- Payment tracking

✅ **Comprehensive Reporting**
- Multiple report types
- Date range filtering
- Print-friendly formats

---

**This system streamlines your entire fertilizer and pesticide business operations!**

