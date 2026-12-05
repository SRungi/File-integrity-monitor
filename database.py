import sqlite3
def create_database():
    database = sqlite3.connect("filehashes.db")
    cursor = database.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS filehashes(
    file_path TEXT PRIMARY KEY,
    sha256 TEXT NOT NULL) """)

    database.commit()
    database.close()
def save_hash(file_path, file_hash):
    database = sqlite3.connect("filehashes.db")
    cursor = database.cursor()

    cursor.execute(""" 
    INSERT INTO filehashes (file_path, sha256)
    VALUES (?,?)
    ON CONFLICT(file_path)
    DO UPDATE SET sha256 = excluded.sha256
    """, (str(file_path), file_hash))

    database.commit()
    database.close()

def get_hash(file_path):
    database = sqlite3.connect("filehashes.db")
    cursor = database.cursor()

    cursor.execute("""
    SELECT sha256 from filehashes
    WHERE file_path = ? """, (str(file_path),))

    hash = cursor.fetchone()
    database.close()
    return hash[0] if hash else None

