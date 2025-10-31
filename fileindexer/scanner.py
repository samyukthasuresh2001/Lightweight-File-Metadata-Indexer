import os
import hashlib
from datetime import datetime

def calculate_checksum(file_path):
    """Calculate SHA256 checksum of a file."""
    sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception:
        return None

def scan_directory(directory):
    """Recursively scan a directory and collect file metadata."""
    file_data = []
    for root, _, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                stats = os.stat(file_path)
                file_info = {
                    "name": file,
                    "path": file_path,
                    "size": stats.st_size,
                    "type": os.path.splitext(file)[1].lower(),
                    "created": datetime.fromtimestamp(stats.st_ctime).isoformat(),
                    "modified": datetime.fromtimestamp(stats.st_mtime).isoformat(),
                    "checksum": calculate_checksum(file_path)
                }
                file_data.append(file_info)
            except Exception as e:
                print(f"⚠️ Error scanning {file_path}: {e}")
    return file_data
