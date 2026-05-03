# ============================== API UPDATE UTILS ============================== #
import requests
def fetch_data():
    request = requests.get('http://192.168.0.17:5000')
    print(request.json())

