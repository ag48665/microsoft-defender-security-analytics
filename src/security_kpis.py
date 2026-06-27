import pandas as pd

df = pd.read_csv("data/processed/security_logs_clean.csv")

print("SECURITY KPI REPORT")
print("=" * 40)

total_events = len(df)
open_incidents = len(df[df["status"] == "Open"])
resolved_incidents = len(df[df["status"] == "Resolved"])

critical_incidents = len(df[df["severity"] == "Critical"])
high_incidents = len(df[df["severity"] == "High"])

print(f"Total events: {total_events}")
print(f"Open incidents: {open_incidents}")
print(f"Resolved incidents: {resolved_incidents}")
print(f"Critical incidents: {critical_incidents}")
print(f"High incidents: {high_incidents}")

print("\nTop event types:")
print(df["event_type"].value_counts().head(5))

print("\nTop affected devices:")
print(df["device"].value_counts().head(10))

print("\nTop affected users:")
print(df["user"].value_counts().head(10))

print("\nIncidents by severity:")
print(df["severity"].value_counts())

print("\nIncidents by status:")
print(df["status"].value_counts())


df["event_type"].value_counts().reset_index().to_csv(
    "data/processed/kpi_event_types.csv",
    index=False
)

df["severity"].value_counts().reset_index().to_csv(
    "data/processed/kpi_severity.csv",
    index=False
)

df["device"].value_counts().head(10).reset_index().to_csv(
    "data/processed/kpi_top_devices.csv",
    index=False
)

df["user"].value_counts().head(10).reset_index().to_csv(
    "data/processed/kpi_top_users.csv",
    index=False
)

print("\nKPI files saved in data/processed/")