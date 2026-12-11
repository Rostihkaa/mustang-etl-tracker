import sqlite3
conn = sqlite3.connect('mustang_history.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM savings_log')
rows = cursor.fetchall()
for row in rows:
    print(row)
conn.close()