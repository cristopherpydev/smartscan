import sqlite3
# ================ READ OPS ================ #

# login layer 

def read_user_login_data(username:str, password:str, conn:object, cursor:object)->str:
    '''
    :param username: Username value retrieved from the username text input from the login layer.
    :param password: Password value retrieved from the password text input from the login layer.
    :param conn:
    :param cursor:
    '''
    user_data = 'SELECT * FROM users where username = ?'
    try:
        cursor.execute(user_data, (username,))
        found_user = cursor.fetchone()
    except sqlite3.Error as e:
        print(f"There was an error during fetching data. {e}")

    '''if there is a record, it means that there is an account associated with the user input data'''
    if found_user:
        #although, we need to check if password is the same as the one that is actually stored in DB.
        if found_user[1] != password:
            return 'wrong password'
        return 'found'
    #if not found, then we prepare for the user sign in
    return 'not found'
        
        
    

