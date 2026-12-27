import os
import requests
from dotenv import load_dotenv
from core_logger import logger

load_dotenv()

def send_telegram_alert(message):
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    
    if not token or not chat_id or token == 'your_bot_token_here':
        logger.warning("Configurarea Telegram lipsește sau este placeholder. Se omite notificarea (fallback declarat).")
        return False
        
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=payload, timeout=5)
        response.raise_for_status()
        logger.info("Notificare Telegram trimisă cu succes.")
        return True
    except requests.exceptions.RequestException as e:
        logger.error(f"Eroare la trimiterea notificării Telegram: {e}")
        return False

if __name__ == '__main__':
    try:
        with open('roi_metrics.log', 'r') as f:
            lines = f.readlines()
            last_line = lines[-1].strip() if lines else "Nicio metrică nouă."
            
        msg = f"🚀 *Raport DaRomania B2B*\n\n{last_line}\n\n✅ Pipeline executat cu succes."
        send_telegram_alert(msg)
    except Exception as e:
        logger.error(f"Eroare la citirea metricilor pentru Telegram: {e}")
