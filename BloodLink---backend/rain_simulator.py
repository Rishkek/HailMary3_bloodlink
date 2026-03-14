import sqlite3
import time
import random

DB_PATH = 'hospitals.db'

def setup_db():
    """Ensures the Rain(mm) column exists in the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        # Using double quotes safely allows special characters like parenthesis in column names
        cursor.execute('ALTER TABLE hospitals ADD COLUMN "Rain(mm)" REAL DEFAULT 0.0')
        conn.commit()
        print("Added 'Rain(mm)' column to hospitals.db")
    except sqlite3.OperationalError:
        # Column already exists, safe to ignore
        pass
    finally:
        conn.close()

def simulate_rain():
    setup_db()
    print("Starting Rain Simulator (Updates every 10 minutes)...")

    while True:
        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()

            cursor.execute("SELECT id FROM hospitals")
            hospitals = cursor.fetchall()

            bulk_update_data = []
            for hosp in hospitals:
                hosp_id = hosp[0]
                # 70% chance of 0mm rain, 30% chance of 1mm to 25mm of rain
                rain_amount = round(random.uniform(1.0, 25.0), 1) if random.random() < 0.3 else 0.0
                bulk_update_data.append((rain_amount, hosp_id))

            cursor.executemany('UPDATE hospitals SET "Rain(mm)" = ? WHERE id = ?', bulk_update_data)
            conn.commit()
            conn.close()

            print("🌦️ Rain data updated for all hospitals.")

        except Exception as e:
            print(f"Rain simulator database error: {e}")

        # Sleep for 10 minutes (600 seconds)
        time.sleep(600)

if __name__ == "__main__":
    simulate_rain()