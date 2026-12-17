# Data dictionary (simulated data)

| Field | Unit or type | Meaning |
|---|---|---|
| Work_Order_ID | text | Unique maintenance record |
| Equipment_ID, Equipment_Name, Equipment_Type | text | Unit identity and class |
| Department | text | Owning department |
| Installation_Date | date | Date installed |
| Daily_Run_Hours | hours | Planned running hours per day |
| Operating_Hours | hours | Meter reading at the failure or work date |
| Failure_Date, Failure_Type | date, text | Blank for preventive work |
| Repair_Hours | hours | Active repair time |
| Downtime_Hours | hours | Total time unavailable |
| Maintenance_Type | text | Preventive or Corrective |
| Maintenance_Date | date | Date the work was done |
| Maintenance_Cost | INR | Expenditure |
| Technician_ID | text | Assigned technician |
| Equipment_Status | text | Current status of the unit |
| Priority | text | Low, Medium, High, Critical |
| Event_Date | date, derived | Failure date, otherwise maintenance date |
| Outlier_Flag | true/false, derived | High cost or downtime by the IQR rule |
