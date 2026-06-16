import duckdb
import os

def init_warehouse():
    print("🏛️ Initializing Sentinel Analytical Database Warehouse Engine...")
    
    db_path = "sentinel.db"
    json_data_path = os.path.join("scripts", "enriched_transaction_logs.json")
    
    # Connect to DuckDB (it creates the file automatically if it doesn't exist)
    conn = duckdb.connect(db_path)
    cursor = conn.cursor()
    
    # Create the Bronze Schema
    cursor.execute("CREATE SCHEMA IF NOT EXISTS bronze;")
    
    # Ingest our nested semi-structured JSON directly into a raw Bronze Table
    print("📥 Loading raw semi-structured JSON data into bronze.raw_transactions...")
    cursor.execute(f"""
        CREATE OR REPLACE TABLE bronze.raw_transactions AS 
        SELECT * FROM read_json_auto('{json_data_path}');
    """)
    
    # Verify the landing schema data layout
    row_count = cursor.execute("SELECT COUNT(*) FROM bronze.raw_transactions;").fetchone()[0]
    print(f"✅ Success! Warehouse established.")
    print(f"📊 Total Rows Ingested into Bronze Layer: {row_count}")
    
    # Print out a schema preview
    print("\n🔍 Bronze Raw Column Structural Definitions:")
    cursor.execute("PRAGMA table_info('bronze.raw_transactions');")
    for col in cursor.fetchall():
        print(f" - {col[1]}: {col[2]}")
        
    conn.close()

if __name__ == "__main__":
    init_warehouse()