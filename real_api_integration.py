import os
import requests
from dotenv import load_dotenv
from core_logger import logger

load_dotenv()

def test_real_api_connection():
    logger.info("Testare conexiune API Real...")
    
    endpoint = os.getenv('REAL_API_ENDPOINT')
    api_key = os.getenv('REAL_API_KEY')
    
    if not api_key or api_key == 'your_real_api_key_here':
        logger.warning("API_KEY lipsește sau este placeholder. Conectarea reală este oprită (fallback declarat).")
        return False
        
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    try:
        # Acesta este un request de test. Va fi adaptat la endpoint-ul real (ex: SES, GSM partner)
        response = requests.get(endpoint, headers=headers, timeout=10)
        response.raise_for_status()
        logger.info("Conexiune API Reală stabilită cu succes.")
        return True
    except requests.exceptions.RequestException as e:
        logger.error(f"Eroare la conectarea API Real: {e}")
        return False

if __name__ == '__main__':
    test_real_api_connection()
