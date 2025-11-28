import sqlite3
import sys

db = r"C:\Users\Joao\Desktop\TinderX\BookSwipe\database\livros.db"
try:
    conn = sqlite3.connect(db)
    c = conn.cursor()
    c.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
    rows = c.fetchall()
    print(rows)
except Exception as e:
    print('ERROR', e)
    sys.exit(1)
finally:
    try:
        conn.close()
    except:
        pass
