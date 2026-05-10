import sqlite3

def create_table_users(cursor:object, conn:object):
    '''
    :param cursor: Cursor object that handles the CRUD operations over the database.
    :param conn: Connection object that handles the connection with the database.

    Creates the ```users``` entity in the database structure.
    '''

    table = '''CREATE TABLE users (
        username TEXT,
        password TEXT,
        role TEXT
        );'''
    
    try:
        cursor.execute(table)
    except sqlite3.Error as e:
        print(f"There was an error during table insert. {e}")
        return
    conn.commit()
    return

def create_table_genres(cursor:object, conn:object):
    '''
    :param cursor: Cursor object that handles the CRUD operations over the database.
    :param conn: Connection object that handles the connection with the database.

    Creates the ```genres``` entity, which has a relationship with the ```products``` table in order to
    maintain certain logic during business processing. 

    '''
    table = '''CREATE TABLE genres (
        genre_name TEXT PRIMARY KEY
        );'''
    
    try:
        cursor.execute(table)
    except sqlite3.Error as e:
        print(f"There was an error during table insert. {e}")
        return
    conn.commit()
    return

def create_table_products(cursor:object, conn:object):
    ''':param cursor: Cursor object that handles the CRUD operations over the database.
       :param conn: Connection object that handles the connection with the database.
    
    Creates the ```products``` entity, which has a relationship with the ```genres``` table in order to
    maintain certain logic during business processing. 
    '''
    table = '''CREATE TABLE products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT,
        price FLOAT,
        stock INT,
        image BLOB,
        qr_code_img BLOB,
        qr_code_str TEXT
        );'''
    
    try:
        cursor.execute(table)
    except sqlite3.Error as e:
        print(f"There was an error during table insert. {e}")
        return
    conn.commit()
    return

def create_table_genres_products(cursor:object, conn:object):
    '''
    :param cursor: Cursor object that handles the CRUD operations over the database.  
    :param conn: Connection object that handles the connection with the database.
    
    Creates the intermediate table linking both ```products``` and ```genres``` entities. 
    '''

    table = '''CREATE TABLE genres_products (
        product_id INTEGER,
        genre_id TEXT,
        PRIMARY KEY (product_id, genre_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id),
        FOREIGN KEY (genre_id) REFERENCES genres(genre_id)
        );'''
    
    try:
        cursor.execute(table)
    except sqlite3.Error as e:
        print(f"There was an error during table insert. {e}")
        return
    conn.commit()
    return