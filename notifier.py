import requests
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

def send_update(company: str, role: str, score: int, url: str):
    message = (
        f"✅ *Applied for this job*\n\n"
        f"🏢 *Company:* {company}\n"
        f"👨‍💻 *Role:* {role}\n"
        f"🎯 *Match Score:* {score}%\n"
        f"🔗 [View Job]({url})"
    )
    
    api_url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(api_url, json=payload)
        response.raise_for_status()
    except Exception as e:
        print(f"Failed to send Telegram notification: {e}")