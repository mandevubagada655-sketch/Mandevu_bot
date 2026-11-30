from flask import Flask
import threading
import time
import os
import requests

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"

@app.route('/')
def home():
    return "Mandevu Bot is LIVE! 🔥"

def bot_loop():
    offset = 0
    while True:
        try:
            if BOT_TOKEN:
                r = requests.get(f"{TELEGRAM_API}/getUpdates", params={"offset": offset, "timeout": 10}, timeout=15)
                data = r.json()
                for upd in data.get("result", []):
                    offset = upd["update_id"] + 1
                    msg = upd.get("message", {})
                    chat_id = msg.get("chat", {}).get("id")
                    text = msg.get("text", "")
                    if chat_id and text:
                        if text == "/start":
                            reply = "Welcome to Mandevu Bot! 🔥 Send any message and I will reply."
                        else:
                            reply = f"You said: {text} ✅ Mandevu Bot is working!"
                        requests.post(f"{TELEGRAM_API}/sendMessage", json={"chat_id": chat_id, "text": reply}, timeout=10)
            else:
                print("No BOT_TOKEN yet")
        except Exception as e:
            print("Error:", e)
        time.sleep(2)

if __name__ == '__main__':
    threading.Thread(target=bot_loop, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
