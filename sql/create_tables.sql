CREATE TABLE security_logs (
    id INTEGER PRIMARY KEY,
    timestamp DATETIME,
    user TEXT,
    device TEXT,
    event_type TEXT,
    severity TEXT,
    ip_address TEXT,
    country TEXT,
    status TEXT
);