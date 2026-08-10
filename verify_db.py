import sqlite3

DB_NAME = "dnd5e_srd.db"

def verify():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Get all table names
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name != 'sqlite_sequence'")
    tables = [row[0] for row in cursor.fetchall()]
    
    print(f"{'Table':<20} | {'Count':<10}")
    print("-" * 32)
    
    for table in tables:
        try:
            cursor.execute(f"SELECT count(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"{table:<20} | {count:<10}")
        except Exception as e:
            print(f"{table:<20} | Error: {e}")
            
    # Sample check for data correctness (e.g., Monsters)
    print("\nSample record from monsters:")
    cursor.execute("SELECT name, armor_class, hit_points FROM monsters LIMIT 1")
    row = cursor.fetchone()
    print(row)

    # Verify indexes
    print("\nIndexes:")
    cursor.execute("SELECT name FROM sqlite_master WHERE type='index' AND name NOT LIKE 'sqlite_%'")
    indexes = cursor.fetchall()
    for idx in indexes:
        print(idx[0])

    conn.close()

if __name__ == "__main__":
    verify()