import requests
import hashlib
import time

URL = "https://v1.shadenetwork.io/"
CHECK_INTERVAL = 60

def get_hash():
    return hashlib.md5(requests.get(URL).text.encode()).hexdigest()

last_hash = get_hash()

while True:
    time.sleep(CHECK_INTERVAL)
    
    new_hash = get_hash()
    
    if new_hash != last_hash:
        print("Сайт изменился!")
        last_hash = new_hash
    else:
        print("Без изменений...")
