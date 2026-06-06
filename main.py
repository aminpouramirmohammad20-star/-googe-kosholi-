from flask import Flask, request
import requests

TOKEN = "1090838548:2MFHOv5bHvmtOCIRkBJLpF1pfpkIqMpDp7A"
BASE_URL = f"https://tapi.bale.ai/bot{TOKEN}"

ADMIN_ID = 465260805

app = Flask(__name__)

# 📤 ارسال پیام
def send(chat_id, text):
    requests.post(f"{BASE_URL}/sendMessage", data={
        "chat_id": chat_id,
        "text": text
    })

# 👑 پنل ادمین
def admin_panel(chat_id, text, user_id):
    if user_id != ADMIN_ID:
        return

    if text == "panel":
        send(chat_id,
        "👑 پنل ادمین:\n"
        "ping - تست ربات\n"
        "info - اطلاعات ربات")
    
    elif text == "ping":
        send(chat_id, "🏓 ربات فعاله!")

    elif text == "info":
        send(chat_id,
        "🤖 Joojeh Kosholi Bot\n"
        "⚙️ Status: Online\n"
        "👑 Admin Active")


# 📡 وبهوک
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    msg = data.get("message", {})
    chat_id = msg.get("chat", {}).get("id")
    text = msg.get("text", "")
    user_id = msg.get("from", {}).get("id")

    # 🐣 دستورات عمومی
    if text == "جوجه":
        send(chat_id, "🐣 جوجه کوشولو اینجاست!")

    elif text == "سلام":
        send(chat_id, "سلام 😄")

    # 👑 ادمین
    admin_panel(chat_id, text, user_id)

    return "ok"


app.run(host="0.0.0.0", port=5000)
