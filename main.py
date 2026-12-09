from src.data_loader import load_data

df = load_data()

print("RADTRACK - ENVIRONMENTAL DATA ANALYSIS")
print("-------------------------------------")

print("\nTotal records:", len(df))

print("\nDate range:")
print(df["timestamp"].min())
print(df["timestamp"].max())

print("\nRecords per year:")
print(df.groupby("year").size())

print("\nMissing values:")
print(df.isna().sum())

print("\nFirst five records:")
print(df.head())