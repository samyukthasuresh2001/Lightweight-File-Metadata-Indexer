from fileindexer.core import scan_directory, search_files

def test_scan_and_search():
    scan_directory("sample_data", "test.db")
    results = search_files("test.db", file_type=".txt")
    assert len(results) > 0
    print("✅ Test passed!")

test_scan_and_search()
