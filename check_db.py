
import pymysql

MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '1232',
    'database': 'fertilizer_management',
    'cursorclass': pymysql.cursors.DictCursor
}

def check_columns():
    conn = pymysql.connect(**MYSQL_CONFIG)
    cur = conn.cursor()
    cur.execute("DESCRIBE purchase_invoices")
    columns = cur.fetchall()
    print("Columns in purchase_invoices:")
    for col in columns:
        print(f"- {col['Field']} ({col['Type']})")
    conn.close()

if __name__ == "__main__":
    check_columns()
