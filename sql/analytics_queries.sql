-- Total events
SELECT COUNT(*) AS total_events
FROM security_logs;

-- Incidents by severity
SELECT severity, COUNT(*) AS incident_count
FROM security_logs
GROUP BY severity
ORDER BY incident_count DESC;

-- Incidents by event type
SELECT event_type, COUNT(*) AS event_count
FROM security_logs
GROUP BY event_type
ORDER BY event_count DESC;

-- Top affected devices
SELECT device, COUNT(*) AS incident_count
FROM security_logs
GROUP BY device
ORDER BY incident_count DESC
LIMIT 10;

-- Open vs resolved incidents
SELECT status, COUNT(*) AS incident_count
FROM security_logs
GROUP BY status;