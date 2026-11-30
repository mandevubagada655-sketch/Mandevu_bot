from flask import Flask
import threading
import time
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Mandevu Bot is LIVE! 🔥"

def bot_loop():
    while True:
        print("Bot is running... waiting for signal")
        time.sleep(60)

if __name__ == '__main__':
    threading.Thread(target=bot_loop, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
