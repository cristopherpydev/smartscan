'''Creates the QR when a new product 
is set in the app for inventoring'''

from database import crud, database_init
import qrcode


def create_new_qr_code(product_name:str, cursor:object, path:str, chosen_name:str):
    '''Creates a new qr code in the usr chosen path'''
    try:
        path_name = path+'/{chosen_name}.png'
        img = qrcode.make(product_name)
        img.save(path_name)
        return
    except Exception as e:
        '''yet to improve with a warning dg'''
        print(e)
        return


    

    

    