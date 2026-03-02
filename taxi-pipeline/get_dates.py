import duckdb

conn = duckdb.connect(r"C:\Users\steph\Downloads\dlt homework\taxi-pipeline\taxi_pipeline.duckdb")
schema = 'taxi_pipeline_dataset'
table = 'taxi_trips'

cols = conn.execute("SELECT column_name, data_type FROM information_schema.columns WHERE table_schema = ? AND table_name = ?", [schema, table]).fetchall()
print('Columns:')
for c,t in cols:
    print(f" - {c}: {t}")

date_cols = [c for c,t in cols if 'timestamp' in t.lower() or 'date' in t.lower()]
if not date_cols:
    print('No date/timestamp columns found.')
else:
    for col in date_cols:
        mn = conn.execute(f"SELECT MIN({col}) FROM {schema}.{table}").fetchone()[0]
        mx = conn.execute(f"SELECT MAX({col}) FROM {schema}.{table}").fetchone()[0]
        print(f"{col} -> start: {mn}, end: {mx}")

conn.close()
