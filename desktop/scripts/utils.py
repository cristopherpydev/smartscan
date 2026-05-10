# ============================== API UPDATE UTILS ============================== #

import requests
def fetch_data():
    request = requests.get('http://192.168.0.17:5000')
    print(request.json())

# ============================= OTHER UTILS ==============================  #

def convert_to_binary_data(filename):
    try:
        with open(filename, 'rb') as file:
            blob_data = file.read()
        return blob_data
    except Exception as e:
        print(f"Error while reading img: {e}")
        return None