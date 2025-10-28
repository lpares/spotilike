import sqlite3
import mysql.connector
import sys

def check_db_access(db_url):
    try:
        if db_url.startswith('sqlite:///'):
            # Handle SQLite connection
            db_file_path = db_url.split('///')[-1]
            conn = sqlite3.connect(db_file_path)
            print(f"Successfully connected to SQLite database: {db_file_path}")
        elif db_url.startswith('mysql://'):
            # Handle MySQL connection
            db_info = db_url.split('://')[1].split('@')
            user_pass = db_info[0].split(':')
            host_port_db = db_info[1].split('/')
            print(f"user_pass: {user_pass}")
            print(f"host_port_db: {host_port_db}")
            print(f"db_info: {db_info}")
            print(f"db_url: {db_url}")

            user = user_pass[0]
            password = user_pass[1] if len(user_pass) > 1 else ''
            host_port = host_port_db[0].split(':')
            host = host_port[0]
            port = host_port[1] if len(host_port) > 1 else '3306'
            database = host_port_db[1]
            print(f"user: {user}")
            print(f"password: {password}")
            print(f"host: {host}")
            print(f"port: {port}")
            print(f"database: {database}")

            conn = mysql.connector.connect(
                user=user,
                password=password,
                host=host,
                port=port,
                database=database
            )
            print(f"Successfully connected to MySQL database: {database}")
        else:
            print("Unsupported database URL format")
            return False

        # Close the connection
        conn.close()
        return True
    except (sqlite3.Error, mysql.connector.Error) as e:
        print(f"Error connecting to the database: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python check_db_access.py <database_url>")
        print("Supported URL formats:")
        print("  SQLite: sqlite:///path/to/database.db")
        print("  MySQL: mysql://user:password@host:port/database")
        sys.exit(1)

    db_url = sys.argv[1]
    check_db_access(db_url)

