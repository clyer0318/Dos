import requests
import threading

target_url = "http://127.0.0.1:59662/test"

def send_request():
    while True:
        try:
            response = requests.get(target_url)
            print(f"Sent request to {target_url}, Status Code: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"Error: {e}")
            

def start_attack(thread_count):
    threads = []
    for i in range(thread_count):
        thread = threading.Thread(target=send_request)
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()

if __name__ == "__main__":
    thread_count = 200
    start_attack(thread_count)