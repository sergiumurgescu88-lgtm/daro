import os
import csv
import resend
from dotenv import load_dotenv
from core_logger import logger
from content_generator import generate_email_content

load_dotenv()

def send_pilot_email():
    logger.info("Inițializare trimitere email pilot prin Resend...")
    
    api_key = os.getenv('RESEND_API_KEY', '')
    if not api_key or api_key == 'your_resend_api_key_here':
        logger.warning("RESEND_API_KEY lipsește. Trimiterea emailului este oprită (fallback declarat).")
        return False
    
    resend.api_key = api_key
    sender = os.getenv('RESEND_SENDER_EMAIL', 'onboarding@resend.dev')
    
    try:
        with open('target_leads.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            target_lead = next(reader) # Luăm primul lead din listă pentru test
            
        subject = f"Propunere pilot: Economisire timp pentru {target_lead.get('Nume_Companie')}"
        body_html = generate_email_content(target_lead).replace('\n', '<br>')
        
        params = {
            "from": f"DaRomania <{sender}>",
            "to": [target_lead.get('Email', 'test@example.com')],
            "subject": subject,
            "html": body_html
        }
        
        email = resend.Emails.send(params)
        logger.info(f"Email trimis cu succes prin Resend! ID: {email['id']}")
        return True
    except Exception as e:
        logger.error(f"Eroare Resend: {e}")
        return False

if __name__ == '__main__':
    send_pilot_email()
