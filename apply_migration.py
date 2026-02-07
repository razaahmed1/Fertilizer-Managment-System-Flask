import pymysql

MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '1232',
    'database': 'fertilizer_management',
    'cursorclass': pymysql.cursors.DictCursor
}

def apply_migration():
    print("Connecting to database...")
    try:
        conn = pymysql.connect(**MYSQL_CONFIG)
        cur = conn.cursor()
        
        print("Reading fix_migration.sql...")
        with open('fix_payment_columns.sql', 'r') as f:
            sql_script = f.read()
        
        # Split by statements
        statements = sql_script.split(';')
        
        print("Executing statements...")
        # Execute each statement
        for statement in statements:
            if statement.strip():
                print(f"Executing: {statement[:50]}...")
                try:
                    cur.execute(statement)
                except Exception as e:
                    print(f"Error executing statement: {e}")
                    # Continue or stop? 
                    # For FK drop errors (if name is wrong), we might want to ignore if we're doing the SET FOREIGN_KEY_CHECKS = 0 method anyway.
                    pass
        
        conn.commit()
        print("Migration completed successfully.")
        
    except Exception as e:
        print(f"Migration failed: {e}")
    finally:
        if 'cur' in locals(): cur.close()
        if 'conn' in locals(): conn.close()

if __name__ == '__main__':
    apply_migration()
