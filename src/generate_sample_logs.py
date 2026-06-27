import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

NUM_RECORDS = 10000

event_types = [
    "Malware Detected",
    "Phishing Attempt",
    "Successful Login",
    "Failed Login",
    "Ransomware Activity",
    "USB Connected",
    "Firewall Alert"
]

severity_levels = ["Low", "Medium", "High", "Critical"]

devices = [f"PC-{i:03}" for i in range(1, 101)]

rows = []

for _ in range(NUM_RECORDS):
    rows.append({
        "timestamp": fake.date_time_between(
            start_date="-90d",
            end_date="now"
        ),
        "user": fake.user_name(),
        "device": random.choice(devices),
        "event_type": random.choice(event_types),
        "severity": random.choice(severity_levels),
        "ip_address": fake.ipv4_public(),
        "country": fake.country(),
        "status": random.choice(["Open", "Resolved"])
    })

df = pd.DataFrame(rows)

df = df.sort_values("timestamp")

df.to_csv(
    "data/raw/security_logs.csv",
    index=False
)

print(f"Generated {len(df)} security logs.")
print(df.head())