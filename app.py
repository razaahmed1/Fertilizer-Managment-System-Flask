
from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'

DATABASE = 'simple_crud.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ==================== AUTH DECORATOR ====================
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


# ==================== INITIALIZE DB ====================
def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL
    )''')
    cur.execute('''CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT
    )''')
    conn.commit()
    conn.close()

# ==================== ROUTES ====================

# ==================== AUTH ROUTES ====================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""

    # ==================== ROUTES ====================
    @app.route('/')
    def index():
        if 'user_id' in session:
            return redirect(url_for('items'))
        return redirect(url_for('login'))

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form['username']
            email = request.form['email']
            password = request.form['password']
            confirm_password = request.form['confirm_password']
            if password != confirm_password:
                flash('Passwords do not match!', 'danger')
                return redirect(url_for('register'))
            conn = get_db()
            cur = conn.cursor()
            cur.execute('SELECT * FROM users WHERE username = ? OR email = ?', (username, email))
            if cur.fetchone():
                flash('Username or email already exists!', 'danger')
                conn.close()
                return redirect(url_for('register'))
            password_hash = generate_password_hash(password)
            cur.execute('INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)', (username, email, password_hash))
            conn.commit()
            conn.close()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        return render_template('register.html')

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']
            conn = get_db()
            cur = conn.cursor()
            cur.execute('SELECT * FROM users WHERE username = ?', (username,))
            user = cur.fetchone()
            conn.close()
            if user and check_password_hash(user['password_hash'], password):
                session['user_id'] = user['id']
                session['username'] = user['username']
                flash('Logged in successfully!', 'success')
                return redirect(url_for('items'))
            else:
                flash('Invalid username or password', 'danger')
        return render_template('login.html')

    @app.route('/logout')
    def logout():
        session.clear()
        flash('Logged out successfully!', 'info')
        return redirect(url_for('login'))

    # ==================== SIMPLE CRUD FOR ITEMS ====================
    @app.route('/items')
    @login_required
    def items():
        conn = get_db()
        cur = conn.cursor()
        cur.execute('SELECT * FROM items')
        items = cur.fetchall()
        conn.close()
        return render_template('items.html', items=items)

    @app.route('/items/add', methods=['GET', 'POST'])
    @login_required
    def add_item():
        if request.method == 'POST':
            name = request.form['name']
            description = request.form['description']
            conn = get_db()
            cur = conn.cursor()
            cur.execute('INSERT INTO items (name, description) VALUES (?, ?)', (name, description))
            conn.commit()
            conn.close()
            flash('Item added!', 'success')
            return redirect(url_for('items'))
        return render_template('add_item.html')

    @app.route('/items/edit/<int:item_id>', methods=['GET', 'POST'])
    @login_required
    def edit_item(item_id):
        conn = get_db()
        cur = conn.cursor()
        if request.method == 'POST':
            name = request.form['name']
            description = request.form['description']
            cur.execute('UPDATE items SET name = ?, description = ? WHERE id = ?', (name, description, item_id))
            conn.commit()
            conn.close()
            flash('Item updated!', 'success')
            return redirect(url_for('items'))
        cur.execute('SELECT * FROM items WHERE id = ?', (item_id,))
        item = cur.fetchone()
        conn.close()
        return render_template('edit_item.html', item=item)

    @app.route('/items/delete/<int:item_id>')
    @login_required
    def delete_item(item_id):
        conn = get_db()
        cur = conn.cursor()
        cur.execute('DELETE FROM items WHERE id = ?', (item_id,))
        conn.commit()
        conn.close()
        flash('Item deleted!', 'info')
        return redirect(url_for('items'))

    # ==================== MAIN ====================
    if __name__ == '__main__':
        if not os.path.exists(DATABASE):
            init_db()
        app.run(debug=True)
    """List all companies"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM companies ORDER BY company_name")
    companies = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('companies.html', companies=companies)

@app.route('/companies/add', methods=['GET', 'POST'])
@login_required
def add_company():
    """Add new company"""
    if request.method == 'POST':
        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO companies (company_name, contact_person, phone, email, address, city, state)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (request.form['company_name'], request.form['contact_person'], 
              request.form['phone'], request.form['email'], 
              request.form['address'], request.form['city'], request.form['state']))
        conn.commit()
        cur.close()
        conn.close()
        flash('Company added successfully!', 'success')
        return redirect(url_for('companies'))
    return render_template('add_company.html')

@app.route('/companies/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_company(id):
    """Edit company"""
    conn = get_db()
    cur = conn.cursor()
    if request.method == 'POST':
        cur.execute("""
            UPDATE companies 
            SET company_name = %s, contact_person = %s, phone = %s, 
                email = %s, address = %s, city = %s, state = %s
            WHERE company_id = %s
        """, (request.form['company_name'], request.form['contact_person'],
              request.form['phone'], request.form['email'],
              request.form['address'], request.form['city'], 
              request.form['state'], id))
        conn.commit()
        cur.close()
        conn.close()
        flash('Company updated successfully!', 'success')
        return redirect(url_for('companies'))
    
    cur.execute("SELECT * FROM companies WHERE company_id = %s", (id,))
    company = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('edit_company.html', company=company)

@app.route('/companies/delete/<int:id>')
@login_required
def delete_company(id):
    """Delete company"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM companies WHERE company_id = %s", (id,))
    
    # Reset ID if table is empty
    cur.execute("SELECT COUNT(*) as total FROM companies")
    if cur.fetchone()['total'] == 0:
        cur.execute("ALTER TABLE companies AUTO_INCREMENT = 1")
    
    conn.commit()
    cur.close()
    conn.close()
    flash('Company deleted successfully!', 'success')
    return redirect(url_for('companies'))

# Product management routes removed


# ==================== STOCK MANAGEMENT ====================

@app.route('/stock')
@login_required
def stock():
    """View stock balance"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT *
        FROM stock_balance
        ORDER BY product_name, batch_number
    """)
    stock = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('stock.html', stock=stock, today=date.today())

@app.route('/stock/in', methods=['GET', 'POST'])
@login_required
def stock_in():
    """Stock In - Purchase from company"""
    conn = get_db()
    cur = conn.cursor()
    
    if request.method == 'POST':
        # Create purchase invoice
        invoice_number = generate_invoice_number('PUR')
        company_id = request.form['company_id']
        purchase_date = request.form['purchase_date']
        notes = request.form.get('notes', '')
        
        # Calculate total
        total_amount = 0
        items = []
        i = 0
        while f'product_name_{i}' in request.form:
            product_name = request.form[f'product_name_{i}']
            category = request.form[f'category_{i}']
            unit = request.form[f'unit_{i}']
            sale_price = float(request.form[f'sale_price_{i}'])
            batch_number = request.form[f'batch_number_{i}']
            quantity = float(request.form[f'quantity_{i}'])
            unit_price = float(request.form[f'unit_price_{i}'])
            expiry_date = request.form.get(f'expiry_date_{i}') or None
            total_price = quantity * unit_price
            total_amount += total_price
            
            items.append({
                'product_name': product_name,
                'category': category,
                'unit': unit,
                'sale_price': sale_price,
                'batch_number': batch_number,
                'quantity': quantity,
                'unit_price': unit_price,
                'expiry_date': expiry_date,
                'total_price': total_price
            })
            i += 1
        
        # Payment Details
        payment_status = request.form['payment_status']
        if payment_status == 'Cleared':
            amount_paid = total_amount
            balance_amount = 0
        elif payment_status == 'Pending':
            amount_paid = 0
            balance_amount = total_amount
        else: # Installment
            amount_paid = float(request.form.get('amount_paid', 0))
            balance_amount = total_amount - amount_paid

        # Insert purchase invoice
        cur.execute("""
            INSERT INTO purchase_invoices (invoice_number, company_id, purchase_date, total_amount, notes, payment_status, amount_paid, balance_amount)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (invoice_number, company_id, purchase_date, total_amount, notes, payment_status, amount_paid, balance_amount))
        purchase_id = cur.lastrowid
        
        # Insert purchase items and update stock
        for item in items:
            cur.execute("""
                INSERT INTO purchase_items (purchase_id, product_name, category, unit, batch_number, quantity, unit_price, expiry_date, total_price)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (purchase_id, item['product_name'], item['category'], item['unit'], item['batch_number'], 
                  item['quantity'], item['unit_price'], item['expiry_date'], item['total_price']))
            
            # Update stock
            update_stock(item['product_name'], item['batch_number'], item['quantity'], 'in', item['expiry_date'], 
                         category=item['category'], unit=item['unit'], sale_price=item['sale_price'])
        
        conn.commit()
        cur.close()
        conn.close()
        flash(f'Purchase invoice {invoice_number} created successfully!', 'success')
        return redirect(url_for('purchases'))
    
    # GET request - show form
    cur.execute("SELECT * FROM companies ORDER BY company_name")
    companies = cur.fetchall()
    
    cur.close()
    conn.close()
    return render_template('stock_in.html', companies=companies, date=date)

@app.route('/stock/out', methods=['GET', 'POST'])
@login_required
def stock_out():
    """Stock Out - Sale to shop"""
    conn = get_db()
    cur = conn.cursor()
    
    if request.method == 'POST':
        # Create sale invoice
        invoice_number = generate_sale_invoice_number()
        shop_id = request.form['shop_id']
        sale_date = request.form['sale_date']
        payment_type = request.form['payment_type']
        notes = request.form.get('notes', '')
        
        # Calculate total
        total_amount = 0
        items = []
        i = 0
        while f'product_name_{i}' in request.form:
            product_name = request.form[f'product_name_{i}']
            batch_number = request.form[f'batch_number_{i}']
            quantity = float(request.form[f'quantity_{i}'])
            unit_price = float(request.form[f'unit_price_{i}'])
            unit = request.form.get(f'unit_{i}', 'kg') # Default or retrieve hidden
            total_price = quantity * unit_price
            total_amount += total_price
            
            items.append({
                'product_name': product_name,
                'batch_number': batch_number,
                'quantity': quantity,
                'unit_price': unit_price,
                'total_price': total_price,
                'unit': unit
            })
            i += 1
        
        # Check stock availability
        for item in items:
            cur.execute("""
                SELECT balance FROM stock_balance 
                WHERE product_name = %s AND batch_number = %s
            """, (item['product_name'], item['batch_number']))
            stock = cur.fetchone()
            if not stock or float(stock['balance']) < item['quantity']:
                cur.close()
                conn.close()
                flash(f'Insufficient stock for product batch {item["batch_number"]}!', 'danger')
                return redirect(url_for('stock_out'))
        
        # Insert sale invoice
        payment_status = 'Paid' if payment_type == 'Cash' else 'Pending'
        cur.execute("""
            INSERT INTO sales_invoices (invoice_number, shop_id, sale_date, total_amount, payment_type, payment_status, notes)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (invoice_number, shop_id, sale_date, total_amount, payment_type, payment_status, notes))
        sale_id = cur.lastrowid
        
        # Insert sale items and update stock
        for item in items:
            cur.execute("""
                INSERT INTO sales_items (sale_id, product_name, unit, batch_number, quantity, unit_price, total_price)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (sale_id, item['product_name'], item['unit'], item['batch_number'], 
                  item['quantity'], item['unit_price'], item['total_price']))
            
            # Update stock
            # Note: We aren't capturing 'unit' from stock_out form usually, but we should fetch it or pass it.
            # Only product_name and batch needed for update logic.
            if not update_stock(item['product_name'], item['batch_number'], item['quantity'], 'out'):
                cur.close()
                conn.close()
                return redirect(url_for('stock_out'))
        
        conn.commit()
        cur.close()
        conn.close()
        flash(f'Sale invoice {invoice_number} created successfully!', 'success')
        return redirect(url_for('sales'))
    
    # GET request - show form
    cur.execute("SELECT * FROM shops ORDER BY shop_name")
    shops = cur.fetchall()
    
    cur.execute("""
        SELECT *
        FROM stock_balance
        WHERE balance > 0
        ORDER BY product_name, batch_number
    """)
    available_stock = cur.fetchall()
    
    cur.close()
    conn.close()
    return render_template('stock_out.html', shops=shops, available_stock=available_stock, date=date)

@app.route('/api/stock/<product_name>/<batch_number>')
@login_required
def get_stock_info(product_name, batch_number):
    """Get stock information for a product batch"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT *
        FROM stock_balance
        WHERE product_name = %s AND batch_number = %s
    """, (product_name, batch_number))
    stock = cur.fetchone()
    if stock:
        cur.close()
        conn.close()
        return jsonify({
            'balance': float(stock['balance']),
            'sale_price': float(stock['sale_price']),
            'product_name': stock['product_name']
        })
    cur.close()
    conn.close()
    return jsonify({'error': 'Stock not found'}), 404

# ==================== SHOP MANAGEMENT ====================

@app.route('/shops')
@login_required
def shops():
    """List all shops"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM shops ORDER BY shop_name")
    shops = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('shops.html', shops=shops)

@app.route('/shops/add', methods=['GET', 'POST'])
@login_required
def add_shop():
    """Add new shop"""
    if request.method == 'POST':
        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO shops (shop_name, owner_name, phone, email, address, area, city, state)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (request.form['shop_name'], request.form['owner_name'],
              request.form['phone'], request.form['email'],
              request.form['address'], request.form['area'],
              request.form['city'], request.form['state']))
        conn.commit()
        cur.close()
        conn.close()
        flash('Shop added successfully!', 'success')
        return redirect(url_for('shops'))
    return render_template('add_shop.html')

@app.route('/shops/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_shop(id):
    """Edit shop"""
    conn = get_db()
    cur = conn.cursor()
    if request.method == 'POST':
        cur.execute("""
            UPDATE shops 
            SET shop_name = %s, owner_name = %s, phone = %s, 
                email = %s, address = %s, area = %s, city = %s, state = %s
            WHERE shop_id = %s
        """, (request.form['shop_name'], request.form['owner_name'],
              request.form['phone'], request.form['email'],
              request.form['address'], request.form['area'],
              request.form['city'], request.form['state'], id))
        conn.commit()
        flash('Shop updated successfully!', 'success')
        cur.close()
        conn.close()
        return redirect(url_for('shops'))
    
    cur.execute("SELECT * FROM shops WHERE shop_id = %s", (id,))
    shop = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('edit_shop.html', shop=shop)

@app.route('/shops/delete/<int:id>')
@login_required
def delete_shop(id):
    """Delete shop"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM shops WHERE shop_id = %s", (id,))
    
    # Reset ID if table is empty
    cur.execute("SELECT COUNT(*) as total FROM shops")
    if cur.fetchone()['total'] == 0:
        cur.execute("ALTER TABLE shops AUTO_INCREMENT = 1")
    
    conn.commit()
    flash('Shop deleted successfully!', 'success')
    cur.close()
    conn.close()
    return redirect(url_for('shops'))

# ==================== SALES & INVOICING ====================

@app.route('/sales')
@login_required
def sales():
    """List all sales invoices"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT si.*, s.shop_name, s.owner_name
        FROM sales_invoices si
        JOIN shops s ON si.shop_id = s.shop_id
        ORDER BY si.sale_date DESC, si.created_at DESC
    """)
    sales = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('sales.html', sales=sales)

@app.route('/sales/view/<int:id>')
@login_required
def view_sale(id):
    """View sale invoice details"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT si.*, s.shop_name, s.owner_name, s.phone, s.address, s.city
        FROM sales_invoices si
        JOIN shops s ON si.shop_id = s.shop_id
        WHERE si.sale_id = %s
    """, (id,))
    sale = cur.fetchone()
    
    cur.execute("""
        SELECT *
        FROM sales_items
        WHERE sale_id = %s
    """, (id,))
    items = cur.fetchall()
    
    cur.close()
    conn.close()
    return render_template('view_sale.html', sale=sale, items=items)

@app.route('/purchases')
@login_required
def purchases():
    """List all purchase invoices"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT pi.*, c.company_name
        FROM purchase_invoices pi
        JOIN companies c ON pi.company_id = c.company_id
        ORDER BY pi.purchase_date DESC, pi.created_at DESC
    """)
    purchases = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('purchases.html', purchases=purchases)

@app.route('/purchases/view/<int:id>')
@login_required
def view_purchase(id):
    """View purchase invoice details"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT pi.*, c.company_name, c.contact_person, c.phone, c.address, c.city
        FROM purchase_invoices pi
        JOIN companies c ON pi.company_id = c.company_id
        WHERE pi.purchase_id = %s
    """, (id,))
    purchase = cur.fetchone()
    
    cur.execute("""
        SELECT *
        FROM purchase_items
        WHERE purchase_id = %s
    """, (id,))
    items = cur.fetchall()
    
    cur.close()
    conn.close()
    return render_template('view_purchase.html', purchase=purchase, items=items)

# ==================== REPORTS ====================

@app.route('/reports')
@login_required
def reports():
    """Reports dashboard"""
    return render_template('reports.html')

@app.route('/reports/stock')
@login_required
def stock_report():
    """Stock report"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT *,
               CASE 
                   WHEN expiry_date < CURDATE() THEN 'Expired'
                   WHEN expiry_date <= DATE_ADD(CURDATE(), INTERVAL 30 DAY) THEN 'Expiring Soon'
                   ELSE 'Valid'
               END as status
        FROM stock_balance
        WHERE balance > 0
        ORDER BY product_name, batch_number
    """)
    stock = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('stock_report.html', stock=stock)

@app.route('/reports/profit_loss')
@login_required
def profit_loss_report():
    """Profit & Loss report"""
    conn = get_db()
    cur = conn.cursor()
    
    # Get date range
    start_date = request.args.get('start_date', date.today().replace(day=1).isoformat())
    end_date = request.args.get('end_date', date.today().isoformat())
    
    # Total sales
    cur.execute("""
        SELECT SUM(total_amount) as total FROM sales_invoices
        WHERE sale_date BETWEEN %s AND %s
    """, (start_date, end_date))
    total_sales = cur.fetchone()['total'] or 0
    
    # Total purchases
    cur.execute("""
        SELECT SUM(total_amount) as total FROM purchase_invoices
        WHERE purchase_date BETWEEN %s AND %s
    """, (start_date, end_date))
    total_purchases = cur.fetchone()['total'] or 0
    
    # Calculate profit (convert Decimal to float for calculation)
    profit = float(total_sales or 0) - float(total_purchases or 0)
    
    # Sales by category
    cur.execute("""
        SELECT sb.category, SUM(si.total_price) as total
        FROM sales_items si
        JOIN sales_invoices s ON si.sale_id = s.sale_id
        LEFT JOIN stock_balance sb ON si.product_name = sb.product_name AND si.batch_number = sb.batch_number
        WHERE s.sale_date BETWEEN %s AND %s
        GROUP BY sb.category
    """, (start_date, end_date))
    sales_by_category = cur.fetchall()
    
    cur.close()
    conn.close()
    
    return render_template('profit_loss_report.html',
                         total_sales=total_sales,
                         total_purchases=total_purchases,
                         profit=profit,
                         sales_by_category=sales_by_category,
                         start_date=start_date,
                         end_date=end_date)

@app.route('/reports/company_purchases')
@login_required
def company_purchases_report():
    """Company-wise purchases report"""
    conn = get_db()
    cur = conn.cursor()
    
    company_id = request.args.get('company_id', None)
    
    if company_id:
        cur.execute("""
            SELECT pi.*, c.company_name
            FROM purchase_invoices pi
            JOIN companies c ON pi.company_id = c.company_id
            WHERE pi.company_id = %s
            ORDER BY pi.purchase_date DESC
        """, (company_id,))
        purchases = cur.fetchall()
        
        cur.execute("SELECT * FROM companies WHERE company_id = %s", (company_id,))
        company = cur.fetchone()
    else:
        cur.execute("""
            SELECT c.company_id, c.company_name, 
                   COUNT(pi.purchase_id) as total_invoices,
                   SUM(pi.total_amount) as total_amount
            FROM companies c
            LEFT JOIN purchase_invoices pi ON c.company_id = pi.company_id
            GROUP BY c.company_id, c.company_name
            ORDER BY total_amount DESC
        """)
        purchases = cur.fetchall()
        company = None
    
    cur.execute("SELECT * FROM companies ORDER BY company_name")
    companies = cur.fetchall()
    
    cur.close()
    conn.close()
    
    return render_template('company_purchases_report.html',
                         purchases=purchases,
                         companies=companies,
                         selected_company=company)

@app.route('/reports/shop_sales')
@login_required
def shop_sales_report():
    """Shop-wise sales report"""
    conn = get_db()
    cur = conn.cursor()
    
    shop_id = request.args.get('shop_id', None)
    
    if shop_id:
        cur.execute("""
            SELECT si.*, s.shop_name
            FROM sales_invoices si
            JOIN shops s ON si.shop_id = s.shop_id
            WHERE si.shop_id = %s
            ORDER BY si.sale_date DESC
        """, (shop_id,))
        sales = cur.fetchall()
        
        cur.execute("SELECT * FROM shops WHERE shop_id = %s", (shop_id,))
        shop = cur.fetchone()
    else:
        cur.execute("""
            SELECT s.shop_id, s.shop_name, 
                   COUNT(si.sale_id) as total_invoices,
                   SUM(si.total_amount) as total_amount
            FROM shops s
            LEFT JOIN sales_invoices si ON s.shop_id = si.shop_id
            GROUP BY s.shop_id, s.shop_name
            ORDER BY total_amount DESC
        """)
        sales = cur.fetchall()
        shop = None
    
    cur.execute("SELECT * FROM shops ORDER BY shop_name")
    shops = cur.fetchall()
    
    cur.close()
    conn.close()
    
    return render_template('shop_sales_report.html',
                         sales=sales,
                         shops=shops,
                         selected_shop=shop)

if __name__ == '__main__':
    app.run(debug=True, port=5000)

