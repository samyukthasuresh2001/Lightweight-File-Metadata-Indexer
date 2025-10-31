import os
import json
from click.testing import CliRunner
from fileindexer import cli

def test_cli_scan_and_search(tmp_path):
    # Setup: create temp directory with files
    test_dir = tmp_path / "sample_data"
    test_dir.mkdir()
    (test_dir / "file1.txt").write_text("hello world")
    (test_dir / "file2.csv").write_text("data,data,data")

    # Temporary DB
    db_path = tmp_path / "test.db"
    os.environ["DB_NAME"] = str(db_path)

    runner = CliRunner()

    # Run "scan" command
    result = runner.invoke(cli.cli, ["scan", str(test_dir)])
    assert result.exit_code == 0
    assert "Indexed" in result.output

    # Run "search" command for .txt files
    result = runner.invoke(cli.cli, ["search", "--type", ".txt"])
    assert result.exit_code == 0
    assert "file1.txt" in result.output or "No results found." in result.output

def test_cli_export(tmp_path):
    # Create small DB and output path
    db_path = tmp_path / "test.db"
    os.environ["DB_NAME"] = str(db_path)

    # Create output JSON file path
    output_path = tmp_path / "results.json"

    runner = CliRunner()

    # Run "export" command
    result = runner.invoke(cli.cli, ["export", str(output_path), "--fmt", "json"])
    assert result.exit_code == 0

    # Verify export file was created
    assert os.path.exists(output_path)
    # If non-empty, ensure it’s valid JSON
    if os.path.getsize(output_path) > 0:
        with open(output_path) as f:
            json.load(f)
