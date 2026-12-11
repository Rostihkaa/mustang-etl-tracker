import sqlite3
from datetime import datetime
from transform import calculate_progress

def save_to_db():
    conn = sqlite3.connect('mustang_history.db')
    cursor = conn.cursor()

    cursor.execute(""" CREATE TABLE IF NOT EXISTS savings_log(
     log_id INTEGER PRIMARY KEY AUTOINCREMENT,
     created_at TEXT,
     my_usdt FLOAT,
     my_btc FLOAT,
     usd_rub FLOAT,
     progress_percent FLOAT)
       """)

    my_usdt, my_btc, usd_rub, percent_progress_mustang = calculate_progress()
    time_now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    cursor.execute("""
    INSERT INTO savings_log(
    created_at, my_usdt, my_btc, usd_rub, progress_percent)
    VALUES (?, ?, ?, ?, ?) """,
    (time_now, my_usdt, round(my_btc, 6), usd_rub, percent_progress_mustang)
    )

    conn.commit()
    conn.close()
    print(f'данные на {time_now} сохранены!')
save_to_db()