# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
"""Initialize a NEW simulated database. Existing files are never overwritten."""
from pathlib import Path
import argparse, json, sqlite3
HERE = Path(__file__).resolve().parent

def seed(path):
    path = Path(path)
    if path.exists():
        raise FileExistsError(path)
    with sqlite3.connect(path) as db:
        # Design your tables before running this script.
        # Put their SQL definitions in schema_example.sql; create it if it is missing.
        # Table columns must match the supplied JSON fields in the same order.
        db.executescript((HERE / 'schema_example.sql').read_text())
        for table in ('flights','hotels','tours','exchange_rates'):
            records = json.loads((HERE.parent / 'data' / f'{table}.json').read_text())
            cols = list(records[0])
            # Identifiers come only from the supplied fixed fixtures, not from user input.
            allowed = [r[1] for r in db.execute(f'PRAGMA table_info({table})')]
            if cols != allowed or any(list(r) != cols for r in records):
                raise ValueError(f'Unexpected schema for {table}')
            db.executemany(f'INSERT INTO {table} ({",".join(cols)}) VALUES ({",".join("?" for _ in cols)})', [tuple(r[c] for c in cols) for r in records])
    return path

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('database', type=Path)
    print(seed(parser.parse_args().database))
