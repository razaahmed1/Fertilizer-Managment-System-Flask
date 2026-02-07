
import pymysql
import os

# Database Configuration
MYSQL_HOST = 'localhost'
MYSQL_USER = 'root'
MYSQL_PASSWORD = '1232'

def run_sql_file(cursor, filename):
    print(f"Executing {filename}...")
    with open(filename, 'r') as f:
        sql_content = f.read()
    
    # Split by semicolon, but this is a simple splitter that might fail on semicolons in strings.
    # Given the schema, it should be fine.
    commands = sql_content.split(';')
    
    for command in commands:
        cleaned_command = command.strip()
        if cleaned_command:
            try:
                cursor.execute(cleaned_command)
            except Exception as e:
                print(f"Error executing command: {cleaned_command[:50]}...")
                print(e)
                # Continue despite errors (e.g. table already exists)

def main():
    try:
        # Connect without database first
        conn = pymysql.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD
        )
        cursor = conn.cursor()
        
        # Create database if not exists (done in schema file too, but good to ensure connection works)
        # Note: The schema file contains 'CREATE DATABASE...' and 'USE...', so we can just run it.
        
        # Execute schema
        run_sql_file(cursor, 'database_schema.sql')
        
        # Execute auth schema
        run_sql_file(cursor, 'auth_schema.sql')

        # Execute updates
        run_sql_file(cursor, 'quick_update_pakistani.sql')
        
        conn.commit()
        print("Database initialized successfully!")
        
    except pymysql.err.OperationalError as e:
        print(f"Error connecting to MySQL: {e}")
        print("Please check if MySQL server is running and credentials are correct.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        if 'conn' in locals() and conn.open:
            cursor.close()
            conn.close()

if __name__ == "__main__":
    main()
