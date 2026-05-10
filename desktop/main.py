from scripts import api, login
from scripts import utils
import threading

# ========================= concurrency must be set in order to keep alive multiple instances ========================== #

if __name__ == '__main__':
    server_thread = threading.Thread(target=api.run_server)
    server_thread.start()
    #=CODING HERE
    # utils.fetch_data()
    login.start_app()
    server_thread.join()