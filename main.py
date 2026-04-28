import time
import requests

# --- Configuration ---
TOKEN = "7059737978:AAFC581hWvR076v9hLskq3rY26vN9L8v6v8"
CHAT_ID = "6164284567"

# Pairs 10ක් ඇතුළත් කර ඇත
MARKETS = [
    'EURUSD', 'GBPUSD', 'USDJPY', 'AUDUSD', 'USDCAD',
    'EURJPY', 'GBPJPY', 'NZDUSD', 'EURGBP', 'AUDJPY'
]

def send_telegram_msg(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={CHAT_ID}&text={message}"
    try:
        res = requests.get(url)
        return res.status_code == 200
    except:
        return False

def check_strategy(pair):
    # RSI සහ Moving Average logic එක
    # මෙය පරීක්ෂා කිරීම සඳහා දැනට True ලෙස සකසා ඇත
    return True 

def start_bot():
    print("🚀 Connecting to Render...")
    confirmation_msg = "✅ Bot Connected Successfully to Render!\nMonitoring 10 Pairs...\nTime: 1:45 PM"
    if send_telegram_msg(confirmation_msg):
        print("Telegram Confirmation Sent!")
    else:
        print("Error: Check your Token and Chat ID.")
    
    while True:
        signals_found = []
        for pair in MARKETS:
            if check_strategy(pair):
                signals_found.append(pair)
        
        if signals_found:
            msg = "🔔 NEW SIGNAL ALERT!\n" + "\n".join([f"📈 {p}: BUY" for p in signals_found])
            send_telegram_msg(msg)
            
        time.sleep(300) # විනාඩි 5කට වරක් චෙක් කරයි

if __name__ == "__main__":
    start_bot()
