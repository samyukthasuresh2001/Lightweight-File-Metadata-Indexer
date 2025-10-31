import os
from fileindexer.scanner import scan_directory

def test_scan_directory(tmp_path):
    # Create temporary test files
    f1 = tmp_path / "test1.txt"
    f2 = tmp_path / "test2.csv"
    f1.write_text("hello world")
    f2.write_text("sample text")

    files = scan_directory(tmp_path)

    # Check at least two files are scanned
    assert len(files) == 2
    # Ensure metadata contains expected keys
    for f in files:
        assert "name" in f
        assert "path" in f
        assert "checksum" in f
