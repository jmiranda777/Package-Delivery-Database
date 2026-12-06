"""Creates a separate DEMO COPY of Brooke's DB with enough fictional records for all required queries.
Does not modify package_delivery.db. Run from the folder holding the original DB.
"""
import sqlite3, shutil
from pathlib import Path
root = Path(__file__).resolve().parent
source = root / 'package_delivery.db'
target = root / 'package_delivery_queries_demo.db'
shutil.copy2(source,target)
con=sqlite3.connect(target)
con.execute('PRAGMA foreign_keys=ON')
# Repair inconsistent existing illustrative record in DEMO COPY only.
con.execute("UPDATE PACKAGE SET status='Delivered' WHERE package_id=1")
con.execute('DELETE FROM PACKAGE_MOVEMENT WHERE package_id=1')
con.executemany('INSERT INTO CUSTOMER VALUES (?,?,?,?,?,?,?,?,?,?)',[
(2,'Avery Carter','4045550202','avery@example.com','123 Main Street','Atlanta','GA','30303','Business','AC1002'),
(3,'Taylor Reed','4045550303','taylor@example.com','77 Oak Road','Macon','GA','31201','Personal',None),
(4,'Morgan Ellis','4045550404','morgan@example.com','123 Main Street','Atlanta','GA','30303','Business','AC1004'),
(5,'Jamie Brooks','4045550505','jamie@example.com','9 Pine Avenue','Decatur','GA','30030','Personal',None),
])
con.execute("INSERT INTO VEHICLE VALUES (3,'1721','Truck','Out of Service')")
packages=[
(2,'PKG10002',2,2,'Casey Brown','2 Hill St, Atlanta, GA','4045551111','Box','Electronics',3.1,'2026-11-24 08:00:00','2026-11-26 18:00:00','In Transit',24.00,'Account','Pending',0,None,None),
(3,'PKG10003',4,1,'Riley Fox','18 Lake Rd, Macon, GA','4785552222','Envelope','Documents',0.5,'2026-11-25 11:00:00','2026-11-30 18:00:00','In Transit',12.00,'Account','Unpaid',0,None,None),
(4,'PKG10004',2,3,'Dana Park','300 Oak St, Atlanta, GA','4045553333','Box','Gift',1.5,'2026-11-23 09:00:00','2026-11-24 18:00:00','Delivered',29.00,'Account','Pending',0,None,None),
(5,'PKG10005',3,1,'Robin Hall','17 Ash Rd, Decatur, GA','4045554444','Box','Books',4.5,'2026-11-20 08:00:00','2026-11-25 18:00:00','Delivered',9.00,'Credit Card','Paid',0,None,None),
(6,'PKG10006',2,1,'Alex Kim','20 Elm St, Atlanta, GA','4045555555','Box','Supplies',2.0,'2026-11-17 10:00:00','2026-11-22 18:00:00','Delivered',11.00,'Account','Unpaid',0,None,None),
(7,'PKG10007',4,2,'Jo Lee','1 Aspen St, Savannah, GA','9125556666','Box','Clothes',6.0,'2026-11-26 06:00:00','2026-11-28 18:00:00','In Transit',20.00,'Account','Pending',0,None,None),
(8,'PKG10008',5,1,'Lee Quinn','6 Birch St, Atlanta, GA','4045557777','Envelope','Letter',0.2,'2026-11-22 11:00:00','2026-11-27 18:00:00','Delivered',8.99,'Credit Card','Paid',0,None,None),
(9,'PKG10009',2,2,'Pat Rivera','33 Vine St, Augusta, GA','7065558888','Box','Shoes',2.2,'2026-11-27 12:00:00','2026-11-29 18:00:00','Delivered',17.00,'Account','Pending',0,None,None),
(10,'PKG10010',1,1,'Sam Lake','11 Walnut St, Macon, GA','4785559999','Box','Gadgets',3.4,'2026-11-19 08:00:00','2026-11-24 18:00:00','Delivered',10.00,'Credit Card','Paid',0,None,None)
]
con.executemany('INSERT INTO PACKAGE VALUES ('+','.join('?'*19)+')',packages)
movements=[
(1,1,None,1,'2026-11-25 09:00:00','2026-11-25 10:00:00'),
(2,1,1,None,'2026-11-25 10:00:00','2026-11-30 15:30:00'),
(3,2,3,None,'2026-11-26 08:00:00',None),
(4,3,3,None,'2026-11-26 09:30:00',None),
(5,4,3,None,'2026-11-24 08:00:00','2026-11-24 11:00:00'),
(6,5,None,2,'2026-11-20 09:00:00','2026-11-21 11:00:00'),
(7,6,1,None,'2026-11-18 08:00:00','2026-11-22 16:00:00'),
(8,7,3,None,'2026-11-26 09:00:00',None),
(9,8,2,None,'2026-11-23 09:00:00','2026-11-27 16:00:00'),
(10,9,2,None,'2026-11-27 14:00:00','2026-11-29 13:00:00'),
(11,10,1,None,'2026-11-19 09:00:00','2026-11-24 16:00:00'),
]
con.executemany('INSERT INTO PACKAGE_MOVEMENT VALUES (?,?,?,?,?,?)',movements)
con.executemany('INSERT INTO DELIVERY VALUES (?,?,?,?,?,?)',[
(2,4,3,'2026-11-24 11:15:00','Delivered','Dana Park'),
(3,5,1,'2026-11-26 09:00:00','Delivered','Robin Hall'),
(4,6,1,'2026-11-22 16:00:00','Delivered','Alex Kim'),
(5,8,2,'2026-11-27 16:00:00','Delivered','Lee Quinn'),
(6,9,2,'2026-11-29 13:00:00','Delivered','Pat Rivera'),
(7,10,1,'2026-11-24 16:00:00','Delivered','Sam Lake'),
])
assert not con.execute('PRAGMA foreign_key_check').fetchall()
con.commit()
print('Created',target)
for (t,) in con.execute("SELECT name FROM sqlite_master WHERE type='table'"):
 print(t,con.execute(f'SELECT count(*) FROM {t}').fetchone()[0])
con.close()
