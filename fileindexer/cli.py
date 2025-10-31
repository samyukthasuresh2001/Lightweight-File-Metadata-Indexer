import click
from fileindexer.scanner import scan_directory
from fileindexer.database import create_table, insert_data, query_data, export_data

@click.group()
def cli():
    """📂 File Metadata Indexer CLI"""
    pass

@cli.command()
@click.argument('directory')
@click.option('--db', default='index.db', help='Path to SQLite database')
def scan(directory, db):
    """Scan a directory and index its files."""
    create_table(db)
    files = scan_directory(directory)
    insert_data(files, db)
    click.echo(f"✅ Indexed {len(files)} files from {directory}")

@cli.command()
@click.option('--db', default='index.db', help='Path to SQLite database')
@click.option('--type', 'file_type', help='Filter by file type (e.g., .txt)')
@click.option('--min-size', type=int, help='Minimum file size (bytes)')
@click.option('--max-size', type=int, help='Maximum file size (bytes)')
@click.option('--start-date', help='Created after date (YYYY-MM-DD)')
@click.option('--end-date', help='Created before date (YYYY-MM-DD)')
def search(db, file_type, min_size, max_size, start_date, end_date):
    """Search indexed files by filters."""
    df = query_data(db, file_type, min_size, max_size, start_date, end_date)
    if df.empty:
        click.echo("⚠️ No results found.")
    else:
        click.echo(df.to_string(index=False))

@cli.command()
@click.argument('output_path')
@click.option('--db', default='index.db', help='Path to SQLite database')
@click.option('--fmt', default='json', help='Export format: json or csv')
def export(output_path, db, fmt):
    """Export all indexed data to JSON or CSV."""
    df = query_data(db)
    export_data(df, output_path, fmt)
    click.echo(f"✅ Exported data to {output_path}")

if __name__ == "__main__":
    cli()
