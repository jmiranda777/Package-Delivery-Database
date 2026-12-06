-- CSC 4710 | Group 16 | Package Delivery Database
-- Queries use SQLite and Brooke's existing seven-table schema.
-- Demonstration accident: truck 1721 on 2026-11-26 at 10:30:00.
-- Reporting period: November 2026. Past-year reporting through Dec 6, 2026.

-- QUERY 1A: Customers with packages aboard truck 1721 at crash time
SELECT DISTINCT c.customer_id, c.customer_name, c.phone, c.email
FROM CUSTOMER AS c
JOIN PACKAGE AS p ON p.customer_id = c.customer_id
JOIN PACKAGE_MOVEMENT AS pm ON pm.package_id = p.package_id
JOIN VEHICLE AS v ON v.vehicle_id = pm.vehicle_id
WHERE v.vehicle_number = '1721'
  AND pm.start_time <= '2026-11-26 10:30:00'
  AND (pm.end_time IS NULL OR pm.end_time > '2026-11-26 10:30:00')
ORDER BY c.customer_name;

-- QUERY 1B: Recipients with packages aboard truck 1721 at crash time
SELECT DISTINCT p.package_id, p.tracking_number,
       p.recipient_name, p.recipient_address, p.recipient_phone
FROM PACKAGE AS p
JOIN PACKAGE_MOVEMENT AS pm ON pm.package_id = p.package_id
JOIN VEHICLE AS v ON v.vehicle_id = pm.vehicle_id
WHERE v.vehicle_number = '1721'
  AND pm.start_time <= '2026-11-26 10:30:00'
  AND (pm.end_time IS NULL OR pm.end_time > '2026-11-26 10:30:00')
ORDER BY p.tracking_number;

-- QUERY 1C: Last successful delivery performed by truck 1721 before crash
SELECT p.tracking_number, p.recipient_name, d.delivered_at,
       v.vehicle_number, d.signed_by
FROM DELIVERY AS d
JOIN PACKAGE AS p ON p.package_id = d.package_id
JOIN VEHICLE AS v ON v.vehicle_id = d.vehicle_id
WHERE v.vehicle_number = '1721'
  AND d.delivery_status = 'Delivered'
  AND d.delivered_at < '2026-11-26 10:30:00'
ORDER BY d.delivered_at DESC
LIMIT 1;

-- QUERY 2: Customer(s) who shipped the most packages in the past year
WITH totals AS (
    SELECT c.customer_id, c.customer_name, COUNT(p.package_id) AS packages_shipped
    FROM CUSTOMER AS c
    JOIN PACKAGE AS p ON p.customer_id = c.customer_id
    WHERE p.ship_date >= '2025-12-06 00:00:00'
      AND p.ship_date < '2026-12-07 00:00:00'
    GROUP BY c.customer_id, c.customer_name
)
SELECT * FROM totals
WHERE packages_shipped = (SELECT MAX(packages_shipped) FROM totals);

-- QUERY 3: Customer(s) with the largest shipping charges in the past year
WITH totals AS (
    SELECT c.customer_id, c.customer_name,
           ROUND(SUM(p.shipping_cost), 2) AS total_shipping_charges
    FROM CUSTOMER AS c
    JOIN PACKAGE AS p ON p.customer_id = c.customer_id
    WHERE p.ship_date >= '2025-12-06 00:00:00'
      AND p.ship_date < '2026-12-07 00:00:00'
    GROUP BY c.customer_id, c.customer_name
)
SELECT * FROM totals
WHERE total_shipping_charges = (SELECT MAX(total_shipping_charges) FROM totals);
-- Note: shipping charges are not the same as verified payments received.

-- QUERY 4: Street with the greatest number of customers
-- Assumes street_address begins with a house number and one space.
-- A dedicated street-name column would be more reliable for real-world addresses.
WITH totals AS (
    SELECT TRIM(SUBSTR(street_address, INSTR(street_address, ' ') + 1)) AS street_name,
           COUNT(*) AS customer_count
    FROM CUSTOMER
    GROUP BY TRIM(SUBSTR(street_address, INSTR(street_address, ' ') + 1))
)
SELECT * FROM totals
WHERE customer_count = (SELECT MAX(customer_count) FROM totals);

-- QUERY 5: Packages delivered after their promised delivery timestamp
SELECT p.tracking_number, c.customer_name, p.promised_delivery,
       d.delivered_at,
       ROUND((julianday(d.delivered_at)-julianday(p.promised_delivery))*24, 2) AS hours_late
FROM PACKAGE AS p
JOIN CUSTOMER AS c ON c.customer_id = p.customer_id
JOIN DELIVERY AS d ON d.package_id = p.package_id
WHERE d.delivery_status = 'Delivered'
  AND d.delivered_at > p.promised_delivery
ORDER BY hours_late DESC;

-- QUERY 6A: Simple customer monthly bills (November 2026)
-- Monthly account balances: unpaid/pending shipments only, not prepaid or paid-card shipments.
SELECT c.customer_id, c.customer_name,
       c.street_address || ', ' || c.city || ', ' || COALESCE(c.state,'') AS billing_address,
       COUNT(p.package_id) AS billable_shipments,
       ROUND(SUM(p.shipping_cost),2) AS amount_owed
FROM CUSTOMER AS c
JOIN PACKAGE AS p ON p.customer_id = c.customer_id
WHERE p.ship_date >= '2026-11-01 00:00:00'
  AND p.ship_date < '2026-12-01 00:00:00'
  AND c.account_type IN ('Business','Contract')
  AND p.payment_status IN ('Pending','Unpaid')
GROUP BY c.customer_id, c.customer_name, c.street_address, c.city, c.state
ORDER BY c.customer_name;

-- QUERY 6B: Monthly bills grouped by service type
SELECT c.customer_name, s.service_name,
       COUNT(*) AS shipment_count,
       ROUND(SUM(p.shipping_cost),2) AS service_charges
FROM PACKAGE AS p
JOIN CUSTOMER AS c ON c.customer_id = p.customer_id
JOIN SHIPPING_SERVICE AS s ON s.service_id = p.service_id
WHERE p.ship_date >= '2026-11-01 00:00:00'
  AND p.ship_date < '2026-12-01 00:00:00'
  AND c.account_type IN ('Business','Contract')
  AND p.payment_status IN ('Pending','Unpaid')
GROUP BY c.customer_id, c.customer_name, s.service_id, s.service_name
ORDER BY c.customer_name, s.service_name;

-- QUERY 6C: Itemized monthly bills
SELECT c.customer_name, p.tracking_number, p.ship_date,
       p.recipient_name, s.service_name,
       ROUND(p.shipping_cost,2) AS charge
FROM PACKAGE AS p
JOIN CUSTOMER AS c ON c.customer_id = p.customer_id
JOIN SHIPPING_SERVICE AS s ON s.service_id = p.service_id
WHERE p.ship_date >= '2026-11-01 00:00:00'
  AND p.ship_date < '2026-12-01 00:00:00'
  AND c.account_type IN ('Business','Contract')
  AND p.payment_status IN ('Pending','Unpaid')
ORDER BY c.customer_name, p.ship_date, p.tracking_number;
