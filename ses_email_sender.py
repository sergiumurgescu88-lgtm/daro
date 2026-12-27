import os
import json
import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv
from core_logger import logger
from content_generator import generate_email_content

load_dotenv()

def send_ses_email():
    logger.info("Inițializare trimitere email prin Amazon SES...")
    
    sender = os.getenv('SES_SENDER_EMAIL', 'verified@yourdomain.com')
    recipient = os.getenv('SES_RECIPIENT_EMAIL', 'test@yourdomain.com')
    aws_region = os.getenv('AWS_REGION', 'us-east-1')
    aws_key = os.getenv('AWS_ACCESS_KEY_ID', '')
    
    if not aws_key or 'your_aws_access_key' in aws_key:
        logger.warning("Credențialele AWS sunt placeholder. Trimiterea emailului este oprită (fallback declarat).")
        return False

    try:
        with open('leads_output.json', 'r') as f:
            leads = json.load(f)
            target_lead = leads[0] if leads else {"name": "Client", "contact": "Echipa", "interest": "colaborare"}
    except FileNotFoundError:
        target_lead = {"name": "Client Potențial", "contact": "Echipa", "interest": "colaborare"}

    subject = f"Propunere colaborare: Automatizare pentru {target_lead.get('name', 'business-ul dvs.')}"
    body_text = generate_email_content(target_lead)

    client = boto3.client(
        'ses', region_name=aws_region,
        aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
        aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY')
    )

    try:
        response = client.send_email(
            Destination={'ToAddresses': [recipient]},
            Message={
                'Body': {'Text': {'Charset': 'UTF-8', 'Data': body_text}},
                'Subject': {'Charset': 'UTF-8', 'Data': subject},
            },
            Source=sender,
        )
        logger.info(f"Email trimis cu succes! MessageId: {response['MessageId']}")
        return True
    except ClientError as e:
        logger.error(f"Eroare Amazon SES: {e.response['Error']['Message']}")
        return False

if __name__ == '__main__':
    send_ses_email()
