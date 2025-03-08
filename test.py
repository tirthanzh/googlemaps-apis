import jmespath
import time
import requests
from datetime import datetime

# Konfigurasi bot Telegram
TELEGRAM_BOT_TOKEN = "7747641858:AAHtHMJhYfMnHPWwNHRLu1udaRHr0JXFU40"
TELEGRAM_CHAT_ID = "-1002270040105_5389"

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = {"chat_id": TELEGRAM_CHAT_ID, "text": message}
    requests.post(url, data=data)

headers = {
    'accept': 'application/json',
    'Content-Type': 'application/x-www-form-urlencoded',
}

data = {
    'grant_type': 'password',
    'username': 'tirtha',
    'password': 'tirthaSE',
    'scope': '',
    'client_id': 'string',
    'client_secret': 'string',
}

headers = {
    'accept': 'application/json',
    'Authorization': f"Bearer {requests.post('http://0.0.0.0:7171/token', headers=headers, data=data).json()['access_token']}",
}

params = {
    'keyword': 'BTC Bintaro',
}

json_data = {}

while True:
    response = requests.post('http://0.0.0.0:7171/search_places', params=params, headers=headers, json=json_data)
    
    popular_real_time = jmespath.search("items[0].popular_real_time", response.json())
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    message = f"Keyword: {params['keyword']}\nPopular Real Time: {popular_real_time}\nWaktu: {current_time}"
    
    # Kirim ke Telegram
    send_telegram_message(message)
    print(message)
    
    time.sleep(5 * 60)
