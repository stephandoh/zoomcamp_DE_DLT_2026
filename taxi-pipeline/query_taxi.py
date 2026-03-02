import duckdb

# Connect to the DuckDB database created by dlt
conn = duckdb.connect(r"C:\Users\steph\Downloads\dlt homework\taxi-pipeline\taxi_pipeline.duckdb")

# Use full schema.table for all queries
table = "taxi_pipeline_dataset.taxi_trips"

# 1. Total number of trips
total_trips = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
print(f"Total trips: {total_trips}")

# 2. Average fare amount
avg_fare = conn.execute(f"SELECT AVG(Fare_Amt) FROM {table}").fetchone()[0]
print(f"Average fare amount: {avg_fare:.2f}")

# 3. Total tips collected
total_tips = conn.execute(f"SELECT SUM(Tip_Amt) FROM {table}").fetchone()[0]
print(f"Total tips collected: {total_tips:.2f}")

# 4. Trips grouped by payment type
print("\nTrips by payment type:")
trips_by_payment = conn.execute(f"""
    SELECT Payment_Type, COUNT(*) AS num_trips
    FROM {table}
    GROUP BY Payment_Type
    ORDER BY num_trips DESC
""").fetchall()
for payment_type, num_trips in trips_by_payment:
    print(f"{payment_type}: {num_trips}")

# 5. Average passengers per trip
avg_passengers = conn.execute(f"SELECT AVG(Passenger_Count) FROM {table}").fetchone()[0]
print(f"\nAverage passengers per trip: {avg_passengers:.2f}")

# 6. Maximum fare recorded
max_fare = conn.execute(f"SELECT MAX(Fare_Amt) FROM {table}").fetchone()[0]
print(f"Maximum fare recorded: {max_fare:.2f}")

# 7. Trips with tip greater than $20
high_tip_trips = conn.execute(f"SELECT COUNT(*) FROM {table} WHERE Tip_Amt > 20").fetchone()[0]
print(f"Trips with tip > $20: {high_tip_trips}")

# 8. Optional: Show first 5 trips
print("\nFirst 5 trips:")
first_five = conn.execute(f"SELECT * FROM {table} LIMIT 5").fetchall()
for row in first_five:
    print(row)

# Close the connection
conn.close()