import sqlite3
import os
from .test_data import insert_test_data
from .tables import create_table_users

conn = sqlite3.connect('database.db')

def connect_or_create_db()->tuple[object]:
    '''
    opens or closes the conection 
    with the database.
    
    If there is no database.db file detected in init app lifecycle,
    then test data is inserted in order to test during develop phase.'''

    if not os.path.isfile('./database/database.db'):
        print("First load of the database. Creating.")
        conn = sqlite3.connect('./database/database.db')
        cur = conn.cursor()
        create_table_users(cur, conn)
        insert_test_data(cur, conn)
        conn.commit()
        return(conn, cur)
    else:
        print("Database found. Loading.")
        conn = sqlite3.connect('./database/database.db')
        cur = conn.cursor()
        return (conn, cur)
