# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
from pathlib import Path
import sqlite3

def search_hotels(db_path: Path, destination: str):
    if not isinstance(destination,str) or not 1 <= len(destination) <= 100:
        raise ValueError('Invalid destination')
    uri = Path(db_path).resolve().as_uri() + '?mode=ro'
    with sqlite3.connect(uri, uri=True) as db:
        return db.execute('SELECT id, destination, nightly_minor, currency FROM hotels WHERE destination = ?', (destination,)).fetchall()
