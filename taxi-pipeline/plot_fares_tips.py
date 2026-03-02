import duckdb
import matplotlib.pyplot as plt
import numpy as np

# Connect to DuckDB with attach
db_path = r"C:\Users\steph\Downloads\dlt homework\taxi-pipeline\taxi_pipeline.duckdb"
try:
    conn = duckdb.connect(":memory:")
    conn.execute(f"ATTACH '{db_path}' AS db (READ_ONLY)")
    
    # Fetch fare_amount and tips
    table = "db.taxi_pipeline_dataset.taxi_trips"
    fares = conn.execute(f"SELECT fare_amt FROM {table} WHERE fare_amt > 0").fetchall()
    tips = conn.execute(f"SELECT tip_amt FROM {table} WHERE tip_amt > 0").fetchall()
except Exception as e:
    print(f"ATTACH failed, trying direct connection: {e}")
    conn = duckdb.connect(db_path, read_only=True)
    table = "taxi_pipeline_dataset.taxi_trips"
    fares = conn.execute(f"SELECT fare_amt FROM {table} WHERE fare_amt > 0").fetchall()
    tips = conn.execute(f"SELECT tip_amt FROM {table} WHERE tip_amt > 0").fetchall()


# Flatten the results
fares = [f[0] for f in fares]
tips = [t[0] for t in tips]

print(f"Fares: {len(fares)} records, Tips: {len(tips)} records")
print(f"Fare range: ${min(fares):.2f} - ${max(fares):.2f}")
print(f"Tips range: ${min(tips):.2f} - ${max(tips):.2f}")

conn.close()

# Create figure with two y-axes for better comparison
fig, ax1 = plt.subplots(figsize=(12, 6))

# Histogram for fares on primary y-axis
ax1.hist(fares, bins=50, alpha=0.6, label='Fare Amount', color='blue', edgecolor='black')
ax1.set_xlabel('Amount ($)', fontsize=12)
ax1.set_ylabel('Frequency (Fares)', fontsize=12, color='blue')
ax1.tick_params(axis='y', labelcolor='blue')
ax1.set_title('Distribution of Fare Amount and Tips', fontsize=14, fontweight='bold')

# Histogram for tips on secondary y-axis
ax2 = ax1.twinx()
ax2.hist(tips, bins=50, alpha=0.6, label='Tip Amount', color='green', edgecolor='black')
ax2.set_ylabel('Frequency (Tips)', fontsize=12, color='green')
ax2.tick_params(axis='y', labelcolor='green')

# Add legends
ax1.legend(loc='upper right', fontsize=10)
ax2.legend(loc='upper center', fontsize=10)

plt.tight_layout()
plt.savefig('fares_tips_histogram.png', dpi=150, bbox_inches='tight')
print("\nHistogram saved as 'fares_tips_histogram.png'")
plt.show()
