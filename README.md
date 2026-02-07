# Fertilizer and Pesticide Management System

A comprehensive web-based management system for authorized dealers to manage fertilizers, pesticides, and seeds. This system helps you track purchases from manufacturing companies, sales to retail agro shops, and maintain real-time stock balance.

## Features

### Core Modules

1. **Company/Supplier Management**
   - Add, edit, and delete manufacturing companies
   - Store contact details and purchase invoices
   - Track company-wise purchases

2. **Product Management**
   - Manage products (Fertilizers, Sprays, Seeds)
   - Track batch numbers and expiry dates
   - Set purchase and sale prices
   - Calculate profit margins

3. **Stock Management**
   - Stock In: Record purchases from companies
   - Stock Out: Record sales to shops
   - Real-time stock balance tracking
   - Batch-wise stock management
   - Expiry date tracking

4. **Shop (Customer) Management**
   - Add, edit, and delete retail agro shops
   - Store shop owner details and contact information
   - Track shop-wise sales

5. **Sales & Invoicing**
   - Generate sale invoices
   - Support for Cash and Credit sales
   - Track payment status
   - View detailed invoice reports

6. **Purchase Management**
   - Generate purchase invoices
   - Track purchases from companies
   - Monitor payment status

7. **Reports**
   - Stock Report: View current stock with expiry status
   - Profit & Loss Report: Analyze sales vs purchases
   - Company-wise Purchases: Track purchases by company
   - Shop-wise Sales: Track sales by shop

## Technology Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML, CSS, Bootstrap 5, JavaScript
- **Icons**: Bootstrap Icons

## Installation & Setup

### Prerequisites

1. Python 3.8 or higher
2. MySQL Server 5.7 or higher
3. MySQL Workbench (optional, for database management)

### Step 1: Clone or Download the Project

```bash
cd "D:\Python Project"
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Note for Windows users**: If you encounter issues installing `mysqlclient`, you can use:
```bash
pip install pymysql
```
Then update `app.py` to use `pymysql` instead of `mysqlclient`.

### Step 3: Setup MySQL Database

1. Open MySQL Workbench or MySQL Command Line
2. Run the SQL script to create the database and tables:
   ```bash
   mysql -u root -p < database_schema.sql
   ```
   Or manually:
   - Open `database_schema.sql` in MySQL Workbench
   - Execute the script to create the database and tables

3. Update database credentials in `app.py`:
   ```python
   app.config['MYSQL_HOST'] = 'localhost'
   app.config['MYSQL_USER'] = 'root'
   app.config['MYSQL_PASSWORD'] = 'your_password'  # Update this
   app.config['MYSQL_DB'] = 'fertilizer_management'
   ```

### Step 4: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## How the System Works

### Workflow

1. **Setup Phase**:
   - Add manufacturing companies (suppliers)
   - Add products (Fertilizers, Sprays, Seeds)
   - Add retail shops (customers)

2. **Purchase Process (Stock In)**:
   - Select a company
   - Add products with batch numbers, quantities, and expiry dates
   - System automatically:
     - Generates purchase invoice number
     - Updates stock balance
     - Records purchase details

3. **Sales Process (Stock Out)**:
   - Select a shop
   - Add products from available stock
   - System automatically:
     - Checks stock availability
     - Generates sale invoice number
     - Updates stock balance
     - Records sale details

4. **Stock Management**:
   - Real-time stock balance tracking
   - Batch-wise inventory
   - Expiry date monitoring
   - Low stock alerts

5. **Reports & Analytics**:
   - View stock reports with expiry status
   - Analyze profit & loss
   - Track company-wise purchases
   - Track shop-wise sales

## Database Schema

The system uses the following main tables:
- `companies` - Manufacturing companies/suppliers
- `products` - Product catalog
- `product_batches` - Batch tracking
- `shops` - Retail shops/customers
- `purchase_invoices` - Purchase records
- `purchase_items` - Purchase line items
- `sales_invoices` - Sales records
- `sales_items` - Sales line items
- `stock_balance` - Real-time stock tracking
- `payments` - Payment tracking

## Usage Guide

### Adding a Company
1. Navigate to **Companies** → **Add New Company**
2. Fill in company details
3. Click **Save Company**

### Adding a Product
1. Navigate to **Products** → **Add New Product**
2. Enter product name, category, prices
3. Click **Save Product**

### Stock In (Purchase)
1. Navigate to **Stock** → **Stock In**
2. Select company and date
3. Add products with batch numbers
4. System generates invoice automatically

### Stock Out (Sale)
1. Navigate to **Stock** → **Stock Out**
2. Select shop and date
3. Add products from available stock
4. System checks availability and generates invoice

### View Reports
1. Navigate to **Reports**
2. Select the report type
3. Apply filters if needed
4. View or print the report

## Features Highlights

- ✅ Modern, responsive UI with Bootstrap 5
- ✅ Real-time stock tracking
- ✅ Batch number and expiry date management
- ✅ Automatic invoice number generation
- ✅ Stock availability validation
- ✅ Low stock alerts
- ✅ Comprehensive reporting
- ✅ Print-friendly invoice views
- ✅ Cash and Credit sales support

## Troubleshooting

### MySQL Connection Issues
- Ensure MySQL server is running
- Verify database credentials in `app.py`
- Check if database `fertilizer_management` exists

### Import Errors
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- For Windows, you might need to install MySQL client separately

### Port Already in Use
- Change the port in `app.py`: `app.run(debug=True, port=5001)`

## Project Structure

```
Python Project/
├── app.py                 # Main Flask application
├── config.py              # Configuration file
├── database_schema.sql     # Database schema
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── templates/             # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── companies.html
│   ├── products.html
│   ├── stock.html
│   ├── shops.html
│   ├── sales.html
│   ├── purchases.html
│   └── reports/
└── static/                # Static files (CSS, JS, images)
```

## Support

For issues or questions, please check:
1. Database connection settings
2. All dependencies are installed
3. MySQL server is running
4. Database schema is created correctly

## License

This project is created for educational and commercial use.

---

**Happy Managing! 🌾**

