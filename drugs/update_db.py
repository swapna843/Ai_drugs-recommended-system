import sqlite3
import os

def update_database_schema():
    """Add new profile columns to the users table"""
    db_path = 'drugs.db'
    
    if not os.path.exists(db_path):
        print("Database not found!")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # Check if columns already exist
        cursor.execute("PRAGMA table_info(users)")
        columns = [row[1] for row in cursor.fetchall()]
        
        new_columns = [
            ('first_name', 'TEXT DEFAULT ""'),
            ('last_name', 'TEXT DEFAULT ""'),
            ('phone', 'TEXT DEFAULT ""'),
            ('date_of_birth', 'DATE'),
            ('blood_type', 'TEXT DEFAULT ""'),
            ('allergies', 'TEXT DEFAULT ""'),
            ('current_medications', 'TEXT DEFAULT ""'),
            ('medical_conditions', 'TEXT DEFAULT ""'),
            ('language', 'TEXT DEFAULT "en"'),
            ('notifications_enabled', 'BOOLEAN DEFAULT 1'),
            ('data_sharing', 'TEXT DEFAULT "limited"'),
            ('privacy_level', 'TEXT DEFAULT "standard"'),
            ('last_login', 'DATETIME DEFAULT CURRENT_TIMESTAMP')
        ]
        
        for column_name, column_type in new_columns:
            if column_name not in columns:
                print(f"Adding column: {column_name}")
                cursor.execute(f"ALTER TABLE users ADD COLUMN {column_name} {column_type}")
            else:
                print(f"Column {column_name} already exists")
        
        conn.commit()
        print("Database schema updated successfully!")
        
        # Verify the updates
        cursor.execute("PRAGMA table_info(users)")
        updated_columns = [row[1] for row in cursor.fetchall()]
        print(f"Total columns: {len(updated_columns)}")
        
    except Exception as e:
        print(f"Error updating database: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    update_database_schema()
