import sqlite3
# ================ READ OPS ================ #

# login layer 

def read_user_login_data(username:str, password:str, cursor:object)->str:
    '''
    :param username: Username value retrieved from the username text input from the login layer.
    :param password: Password value retrieved from the password text input from the login layer.
    :param cursor: Handles the CRUD operations over the database.
    '''
    user_data = 'SELECT * FROM users where username = ?'
    print(username)
    try:
        cursor.execute(user_data, (username,))
        
        found_user = cursor.fetchone()
        print(found_user)
    except sqlite3.Error as e:
        print(f"There was an error during fetching data. {e}")
        return

    '''if there is a record, it means that there is an account associated with the user input data'''
    if found_user:
        #although, we need to check if password is the same as the one that is actually stored in DB.
        if found_user[1] != password:
            return ('wrong password',)
        return ('found', found_user)
    #if not found, then we prepare for the user sign in
    return ('not found',)
        
def read_all_products(cursor:object)->list[tuple]:
    '''reads out all products from the database and returns a list of tuples dataset.'''
    try:
        cursor.execute('SELECT * FROM products')
        dataset = cursor.fetchall()
    except sqlite3.Error as e:
        pass
    else:
        if dataset:
            return (dataset, 'dataset found')
        return (dataset, 'empty dataset') 
    

