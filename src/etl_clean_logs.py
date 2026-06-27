import pandas as pd


df = pd.read_csv("data/raw/security_logs.csv")

print("Original shape:", df.shape)


df = df.drop_duplicates()


df["timestamp"] = pd.to_datetime(df["timestamp"])


df = df.fillna("Unknown")


df.to_csv("data/processed/security_logs_clean.csv", index=False)

print("Cleaned shape:", df.shape)
print("Clean data saved to data/processed/security_logs_clean.csv")