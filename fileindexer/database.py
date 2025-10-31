import sqlite3
import pandas as pd

def create_table(db_path="index.db"):
    """Create SQLite table if it doesn't exist."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS files (
            name TEXT,
            path TEXT,
            size INTEGER,
            type TEXT,
            created TEXT,
            modified TEXT,
            checksum TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert_data(files, db_path="index.db"):
    """Insert file metadata records into the database."""
    if not files:
        return
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.executemany("""
        INSERT INTO files (name, path, size, type, created, modified, checksum)
        VALUES (:name, :path, :size, :type, :created, :modified, :checksum)
    """, files)
    conn.commit()
    conn.close()

def query_data(db_path="index.db", file_type=None, min_size=None, max_size=None, start_date=None, end_date=None):
    """Query files based on filters."""
    conn = sqlite3.connect(db_path)
    query = "SELECT * FROM files WHERE 1=1"
    params = []

    if file_type:
        query += " AND type = ?"
        params.append(file_type)
    if min_size:
        query += " AND size >= ?"
        params.append(min_size)
    if max_size:
        query += " AND size <= ?"
        params.append(max_size)
    if start_date:
        query += " AND created >= ?"
        params.append(start_date)
    if end_date:
        query += " AND created <= ?"
        params.append(end_date)

    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df

def export_data(df, output_path, fmt="json"):
    """Export query results to JSON or CSV."""
    if df.empty:
        print("⚠️ No data to export.")
        return

    if fmt.lower() == "json":
        df.to_json(output_path, orient="records", indent=4)
    elif fmt.lower() == "csv":
        df.to_csv(output_path, index=False)
    else:
        raise ValueError("❌ Unsupported format. Use 'json' or 'csv'.")
