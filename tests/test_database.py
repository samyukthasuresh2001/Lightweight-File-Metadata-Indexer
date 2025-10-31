import os
import sqlite3
from fileindexer.database import create_table, insert_data, query_data

def test_database_operations(tmp_path):
    db_path = tmp_path / "test.db"
    os.environ["DB_NAME"] = str(db_path)

    # Sample file metadata
    sample_files = [{
        "name": "test1.txt",
        "path": "sample/test1.txt",
        "size": 100,
        "type": ".txt",
        "created": "2025-10-31",
        "modified": "2025-10-31",
        "checksum": "abc123"
    }]

    # Create table & insert data
    create_table()
    insert_data(sample_files)

    # Query data
    df = query_data(file_type=".txt")
    assert not df.empty
    assert df.iloc[0]["name"] == "test1.txt"
