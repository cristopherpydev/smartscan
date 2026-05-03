import sqlite3

def create_table_users(cursor:object, conn:object):
    '''
    :param cursor: Cursor object retrieved from the database controller.
    :param conn: Conection handler retrieved from the database controller.
    
    Creates the ```users``` entity in the database structure.
    '''

    table = '''CREATE TABLE users (
        username TEXT,
        password TEXT
        );'''
    
    try:
        cursor.execute(table)
    except sqlite3.Error as e:
        print(f"There was an error during table insert. {e}")
        return
    conn.commit()
    return

