import sqlite3

def insert_test_data(cursor:object, conn:object):
    '''
    :param cursor: Cursor object retrieved from the database controller.
    :param conn: Conection handler retrieved from the database controller.
    ---

    Foo data to test during development.
    '''
    try:
        data = [('admin', 'admin', 'admin'), ('unicornpotato', '123', 'operator')]
        cursor.executemany(f"INSERT INTO users VALUES (?,?,?)", data)
    except sqlite3.Error as e:
        print(f"There was an error during data insert. {e}")
        return
    conn.commit()
    return