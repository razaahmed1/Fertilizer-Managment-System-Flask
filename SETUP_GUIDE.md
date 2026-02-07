# Quick Setup Guide

## Step-by-Step Installation

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

**If you get errors on Windows with mysqlclient, use:**
```bash
pip install pymysql
```

### Step 2: Setup MySQL Database

1. **Open MySQL Workbench** (or MySQL Command Line)

2. **Create the Database:**
   - Open `database_schema.sql` file
   - Execute the entire script
   - This will create:
     - Database: `fertilizer_management`
     - All required tables
     - Sample data for testing

3. **Alternative (Command Line):**
   ```bash
   mysql -u root -p < database_schema.sql
   ```

### Step 3: Configure Database Connection

Edit `app.py` and update these lines (around line 11-14):

```python
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'your_mysql_password'  # ← Change this
app.config['MYSQL_DB'] = 'fertilizer_management'
```

### Step 4: Run the Application

```bash
python app.py
```

### Step 5: Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

## First Time Usage

1. **Add Companies** (Suppliers)
   - Go to Companies → Add New Company
   - Add at least one company

2. **Add Products**
   - Go to Products → Add New Product
   - Add your products (Fertilizers, Sprays, Seeds)

3. **Add Shops** (Customers)
   - Go to Shops → Add New Shop
   - Add your retail shops

4. **Stock In** (Purchase)
   - Go to Stock → Stock In
   - Select company, add products
   - System will create purchase invoice

5. **Stock Out** (Sale)
   - Go to Stock → Stock Out
   - Select shop, add products
   - System will create sale invoice

## Troubleshooting

### Error: "Can't connect to MySQL server"
- Make sure MySQL server is running
- Check your MySQL password in `app.py`
- Verify database name is correct

### Error: "No module named 'flask'"
- Run: `pip install -r requirements.txt`

### Error: "Table doesn't exist"
- Make sure you ran `database_schema.sql`
- Check database name in `app.py` matches the one in SQL file

### Port 5000 already in use
- Change port in `app.py` last line:
  ```python
  app.run(debug=True, host='0.0.0.0', port=5001)
  ```

## System Workflow

```
1. Setup
   ├── Add Companies (Suppliers)
   ├── Add Products
   └── Add Shops (Customers)

2. Daily Operations
   ├── Stock In (Purchase from Companies)
   └── Stock Out (Sale to Shops)

3. Reports
   ├── Stock Report
   ├── Profit & Loss
   ├── Company Purchases
   └── Shop Sales
```

## Features Overview

✅ **Company Management** - Manage suppliers/manufacturers
✅ **Product Management** - Manage products with categories
✅ **Stock Management** - Real-time inventory tracking
✅ **Shop Management** - Manage retail customers
✅ **Sales Invoicing** - Generate sale invoices
✅ **Purchase Invoicing** - Generate purchase invoices
✅ **Reports** - Comprehensive reporting system
✅ **Batch Tracking** - Track products by batch number
✅ **Expiry Management** - Monitor product expiry dates
✅ **Low Stock Alerts** - Get notified of low stock

## Need Help?

1. Check `README.md` for detailed documentation
2. Verify all steps above are completed
3. Check MySQL server is running
4. Verify database credentials are correct

---

**Ready to start? Run `python app.py` and open http://localhost:5000**

