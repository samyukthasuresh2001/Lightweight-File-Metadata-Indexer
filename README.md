🗂️ Project: Lightweight File Metadata Indexer
📘 Overview

This project scans a given directory, extracts file metadata, and stores it in a SQLite database for quick searching and exporting.
It supports:

Recursive directory scanning

Filtering files by type, date, or size

Exporting results to JSON or CSV

Command Line Interface (CLI) with click

Logging and error handling

Unit tests

Optional Docker support

🚀 Setup Instructions
1️⃣ Install dependencies
pip install -r requirements.txt

2️⃣ Scan a directory
python -m fileindexer.cli scan sample_data --db index.db

3️⃣ Search by file type
python -m fileindexer.cli search --db index.db --type .txt

4️⃣ Export results
python -m fileindexer.cli export output.json --fmt json

🧪 Run Unit Tests
pytest tests/

🧩 Database Schema
Column	Description
name	File name
path	File path
size	File size (bytes)
type	File extension
created	Created date/time
modified	Last modified date/time
checksum	SHA256 checksum
🐳 Run with Docker
docker build -t fileindexer .
docker run -v $(pwd):/app fileindexer

📈 Features

✅ Directory scanning and metadata extraction
✅ SQLite database for indexing
✅ Search by file type, date range, or size
✅ Export to JSON or CSV
✅ Logging and error handling
✅ CLI with click
✅ Unit testing and Docker-ready
