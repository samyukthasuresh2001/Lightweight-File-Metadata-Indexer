import os, hashlib, sqlite3, json, csv, logging
from datetime import datetime

logging.basicConfig(level=logging.INFO, format='%(levelname)s:%(message)s')

def compute_checksum(path):
    sha256 = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()

def scan_directory(directory, db_path="fileindex.db"):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS files (
        name TEXT, path TEXT, size INTEGER, type TEXT,
        created TEXT, modified TEXT, checksum TEXT
    )''')

    for root, _, files in os.walk(directory):
        for f in files:
            path = os.path.join(root, f)
            try:
                stats = os.stat(path)
                size = stats.st_size
                ext = os.path.splitext(f)[1].lower()
                created = datetime.fromtimestamp(stats.st_ctime).isoformat()
                modified = datetime.fromtimestamp(stats.st_mtime).isoformat()
                checksum = compute_checksum(path)
                cur.execute('INSERT INTO files VALUES (?, ?, ?, ?, ?, ?, ?)',
                            (f, path, size, ext, created, modified, checksum))
            except Exception as e:
                logging.error(f"Error processing {path}: {e}")
    conn.commit()
    conn.close()
    logging.info("✅ Scan completed and data stored in database.")

def search_files(db_path, file_type=None, min_size=None, max_size=None, start_date=None, end_date=None):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    query = "SELECT * FROM files WHERE 1=1"
    params = []
    if file_type:
        query += " AND type=?"; params.append(file_type)
    if min_size:
        query += " AND size >= ?"; params.append(min_size)
    if max_size:
        query += " AND size <= ?"; params.append(max_size)
    if start_date:
        query += " AND created >= ?"; params.append(start_date)
    if end_date:
        query += " AND created <= ?"; params.append(end_date)
    cur.execute(query, params)
    rows = cur.fetchall()
    conn.close()
    return rows

def export_results(rows, format="json", output="results.json"):
    if format == "json":
        with open(output, "w") as f: json.dump(rows, f, indent=2)
    elif format == "csv":
        with open(output, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)
    logging.info(f"✅ Results exported to {output}")
