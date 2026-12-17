-- Work orders and cost by maintenance type
SELECT Maintenance_Type, COUNT(*) AS work_orders, ROUND(SUM(Maintenance_Cost)) AS total_cost
FROM maintenance_events GROUP BY Maintenance_Type;
-- Ten units with the highest downtime
SELECT e.Equipment_Name, e.Department, ROUND(SUM(m.Downtime_Hours), 1) AS downtime_hours
FROM maintenance_events m JOIN equipment e ON e.Equipment_ID = m.Equipment_ID
GROUP BY e.Equipment_ID ORDER BY downtime_hours DESC LIMIT 10;
-- Failures and average repair time by department
SELECT e.Department, COUNT(*) AS failures, ROUND(AVG(m.Repair_Hours), 1) AS avg_repair_hours
FROM maintenance_events m JOIN equipment e ON e.Equipment_ID = m.Equipment_ID
WHERE m.Maintenance_Type = 'Corrective' GROUP BY e.Department ORDER BY failures DESC;
-- Units with more than 20 failures
SELECT Equipment_ID, COUNT(*) AS failures FROM maintenance_events
WHERE Failure_Date IS NOT NULL GROUP BY Equipment_ID HAVING COUNT(*) > 20 ORDER BY failures DESC;
