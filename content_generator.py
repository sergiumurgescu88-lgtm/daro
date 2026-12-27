import os, csv
from groq import Groq
from dotenv import load_dotenv
from core_logger import logger

load_dotenv()

def get_valid_groq_model():
    try:
        client = Groq(api_key=os.getenv('GROQ_API_KEY', ''))
        models = client.models.list()
        valid_models = [m.id for m in models.data if 'guard' not in m.id and ('llama' in m.id or 'gemma' in m.id or 'mixtral' in m.id)]
        return valid_models[0] if valid_models else None
    except:
        return None

def generate_email_content(lead):
    logger.info(f"Generare propunere pilot pentru: {lead.get('Nume_Companie')}")
    api_key = os.getenv('GROQ_API_KEY', '')
    proces = lead.get('Proces_De_Automatizat', 'proceselor repetitive')
    ore = lead.get('Valoare_Economisita_Lunar_Ore', 'X')
    nume = lead.get('Nume_Companie', 'business-ul dvs.')
    contact = lead.get('Contact', 'Echipa')
    
    if not api_key or 'your_' in api_key:
        logger.warning("GROQ_API_KEY lipseste. Fallback activat.")
        return f"Salut {contact},\n\nPropunem pentru {nume} un pilot de 3 luni la doar 99$, care include automatizarea: {proces} (economisind ~{ore} ore/lună) și 3 ședințe de consultanță gratuită cu fondatorul, Sergiu, pentru a ne asigura că totul funcționează perfect.\n\nVă interesează o discuție de 15 minute?\n\nEchipa DaRomania"
    
    target_model = get_valid_groq_model()
    if not target_model:
        logger.warning("Niciun model LLM disponibil. Fallback activat.")
        return f"Salut {contact},\n\nPropunem pentru {nume} un pilot de 3 luni la doar 99$, care include automatizarea: {proces} (economisind ~{ore} ore/lună) și 3 ședințe de consultanță gratuită cu fondatorul, Sergiu.\n\nEchipa DaRomania"
    
    try:
        client = Groq(api_key=api_key)
        prompt = f"Scrie un email scurt, profesional și direct către {contact} de la {nume}. Oferă un pilot de 3 luni la doar 99$ pentru a automatiza: {proces} (economisind ~{ore} ore/lună). Menționează că oferta include și 3 ședințe de consultanță gratuită cu fondatorul, Sergiu, pentru a garanta rezultatele. Ton: partenerial, focusat pe outcome, fără jargon tehnic."
        res = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}], 
            model=target_model, 
            temperature=0.7, 
            max_tokens=350
        )
        logger.info(f"Conținut generat cu succes prin Groq (Model: {target_model}).")
        return res.choices[0].message.content
    except Exception as e:
        logger.error(f"Eroare Groq: {e}. Fallback activat.")
        return f"Salut {contact},\n\nPropunem pentru {nume} un pilot de 3 luni la doar 99$, care include automatizarea: {proces} și 3 ședințe de consultanță cu fondatorul, Sergiu.\n\nEchipa DaRomania"

if __name__ == '__main__':
    with open('target_leads.csv', 'r', encoding='utf-8') as f:
        test_lead = next(csv.DictReader(f))
    logger.info(f"OUTPUT GENERAT:\n{generate_email_content(test_lead)}")
