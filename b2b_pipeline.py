import os
import json
import csv
from dotenv import load_dotenv
from core_logger import logger

load_dotenv()

def fetch_b2b_leads():
    logger.info("Incepere preluare date B2B...")
    processed_leads = []
    csv_file = 'target_leads.csv'
    
    if os.path.exists(csv_file):
        logger.info(f"Sursa de date: {csv_file}")
        try:
            with open(csv_file, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    processed_leads.append({
                        'Nume_Companie': row.get('Nume_Companie', ''),
                        'Contact': row.get('Contact', ''),
                        'Email': row.get('Email', ''),
                        'Telefon': row.get('Telefon', ''),
                        'Proces_De_Automatizat': row.get('Proces_De_Automatizat', ''),
                        'Stadiu_Pilot': row.get('Stadiu_Pilot', 'Propus'),
                        'Valoare_Economisita_Lunar_Ore': row.get('Valoare_Economisita_Lunar_Ore', '0')
                    })
            logger.info(f"SUCCESS: {len(processed_leads)} lead-uri procesate din CSV.")
        except Exception as e:
            logger.error(f"Eroare la citirea CSV: {e}")
            return None
    else:
        logger.warning("Fisier CSV negasit.")
        return None

    with open('leads_output.json', 'w', encoding='utf-8') as f:
        json.dump(processed_leads, f, indent=4, ensure_ascii=False)
    return processed_leads

if __name__ == '__main__':
    fetch_b2b_leads()
