"""Rebuild the single final database from project source files.

Usage: python3 build_final_database.py
Run from any location; the script uses its own directory.
The original package_delivery.db is NOT overwritten automatically.
Instead, review the newly built package_delivery_FINAL.db, then replace
package_delivery.db with it after group approval.
"""
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REQUIRED = ['create_tables.py', 'database.py', 'insert_data.py', 'main.py',
            'Group16_demo_data.py', 'Group16_required_queries.sql']
missing = [name for name in REQUIRED if not (ROOT / name).exists()]
if missing:
    raise SystemExit('Missing required files: ' + ', '.join(missing))

with tempfile.TemporaryDirectory(prefix='group16_build_') as folder:
    temp = Path(folder)
    # Execute both scripts in isolation: neither touches the team database.
    subprocess.run([sys.executable, str(ROOT / 'main.py')], cwd=temp, check=True)
    # The demo data script locates its database beside itself; copy it into the build folder.
    (temp / 'Group16_demo_data.py').write_bytes((ROOT / 'Group16_demo_data.py').read_bytes())
    subprocess.run([sys.executable, str(temp / 'Group16_demo_data.py')], cwd=temp, check=True)
    built = temp / 'package_delivery_queries_demo.db'
    with sqlite3.connect(built) as con:
        violations = con.execute('PRAGMA foreign_key_check').fetchall()
        integrity = con.execute('PRAGMA integrity_check').fetchone()[0]
        counts = {t: con.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]
                  for t in ['CUSTOMER','SHIPPING_SERVICE','PACKAGE','VEHICLE','FACILITY',
                            'PACKAGE_MOVEMENT','DELIVERY']}
        assert not violations, f'Foreign key violations: {violations}'
        assert integrity == 'ok', f'Integrity check failed: {integrity}'
        assert counts == {'CUSTOMER':5,'SHIPPING_SERVICE':3,'PACKAGE':10,'VEHICLE':3,
                          'FACILITY':2,'PACKAGE_MOVEMENT':11,'DELIVERY':7}, counts
        assert con.execute("SELECT COUNT(*) FROM VEHICLE WHERE vehicle_number='1721'").fetchone()[0] == 1
        # SQLite backup writes a full, standalone output database, leaving source untouched.
        output = ROOT / 'package_delivery_FINAL.db'
        if output.exists():
            output.unlink()
        with sqlite3.connect(output) as dest:
            con.backup(dest)

print('\nSUCCESS: Built', ROOT / 'package_delivery_FINAL.db')
print('Counts:', counts)
print('Original package_delivery.db remains unchanged.')
print('Test with: python3 Group16_run_queries.py package_delivery_FINAL.db')
