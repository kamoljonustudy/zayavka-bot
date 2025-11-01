import psycopg2


def connect():
    conn = psycopg2.connect(
        dbname="postgres",
        user="postgres",
        password="2011",
        host="localhost",
        port='5432'
    )
    return conn


def create_table():
    conn = connect()
    cursor = conn.cursor()

    # cursor.execute('DROP TABLE IF EXISTS zayavkalar;')

    cursor.execute('''CREATE TABLE IF NOT EXISTS zayavkalar (
                      id SERIAL PRIMARY KEY,
                      telegram_id BIGINT, 
                      name VARCHAR, 
                      phone_number VARCHAR, 
                      age INTEGER)''')
    conn.commit()
    return conn, cursor


def save_info(tg_id, name, phone, age):
    conn, cursor = create_table()
    cursor.execute('''INSERT INTO zayavkalar (telegram_id, name, phone_number, age)
                            VALUES (%s, %s, %s, %s)''', [tg_id, name, phone, age])
    conn.commit()