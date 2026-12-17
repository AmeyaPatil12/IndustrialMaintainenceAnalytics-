DROP TABLE IF EXISTS maintenance_events;
DROP TABLE IF EXISTS equipment;
DROP TABLE IF EXISTS data_quality_log;
CREATE TABLE equipment (
  Equipment_ID TEXT PRIMARY KEY, Equipment_Name TEXT NOT NULL, Equipment_Type TEXT NOT NULL,
  Department TEXT NOT NULL, Installation_Date TEXT, Daily_Run_Hours INTEGER, Equipment_Status TEXT);
CREATE TABLE maintenance_events (
  Work_Order_ID TEXT PRIMARY KEY, Equipment_ID TEXT NOT NULL REFERENCES equipment,
  Technician_ID TEXT, Maintenance_Type TEXT, Maintenance_Date TEXT, Failure_Date TEXT,
  Failure_Type TEXT, Event_Date TEXT, Priority TEXT, Repair_Hours REAL, Downtime_Hours REAL,
  Maintenance_Cost REAL, Operating_Hours INTEGER, Outlier_Flag INTEGER);
CREATE TABLE data_quality_log ("Check" TEXT, Records INTEGER, Action TEXT);
CREATE INDEX idx_event ON maintenance_events (Equipment_ID, Event_Date);
