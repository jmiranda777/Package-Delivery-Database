"""Run Group 16 required SQL queries against a specified SQLite DB.
Usage: python Group16_run_queries.py package_delivery_queries_demo.db
       python Group16_run_queries.py package_delivery.db
"""
import sqlite3, sys
from pathlib import Path
base=Path(__file__).resolve().parent
file=Path(sys.argv[1]) if len(sys.argv)>1 else base/'package_delivery_queries_demo.db'
if not file.exists():
    raise SystemExit(f'Database file not found: {file}')
conn=sqlite3.connect(f'file:{file.resolve()}?mode=ro',uri=True)
conn.row_factory=sqlite3.Row
sql=(base/'Group16_required_queries.sql').read_text()
for section in sql.split(';'):
    lines=section.strip().splitlines()
    label=next((line.strip('- ').strip() for line in lines if line.startswith('-- QUERY')),None)
    if not label: continue
    print('\n'+ '='*72+'\n'+label+'\n'+'='*72)
    try:
        rows=conn.execute(section).fetchall()
        if not rows:
            print('(no matching rows in this database)')
        else:
            for row in rows:
                print(' | '.join(f'{k}: {row[k]}' for k in row.keys()))
    except sqlite3.Error as e:
        print('SQL ERROR:',e)
conn.close()
