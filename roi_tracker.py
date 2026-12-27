import csv
import json
import datetime
from core_logger import logger

def calculate_smart_roi():
    try:
        with open('daromania_business_model.json', 'r') as f:
            model = json.load(f)
        
        total_ore_propuse = 0
        piloti_propusi = 0
        piloti_acceptati = 0
        
        with open('target_leads.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                status = row.get('Stadiu_Pilot', '')
                if status == 'Propus':
                    piloti_propusi += 1
                elif status == 'Acceptat':
                    piloti_acceptati += 1
                
                try:
                    total_ore_propuse += int(row.get('Valoare_Economisita_Lunar_Ore', 0))
                except ValueError:
                    pass
        
        valoare_potentiala_lunara = piloti_acceptati * model.get('pret_serviciu_lunar_eur', 500)
        cheltuieli_totale = model.get('cheltuit_pana_acum_eur', 0) + model.get('cost_pachet_lunar_usd', 0) + model.get('cost_api_estimat_lunar_usd', 0)
        
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"[{timestamp}] Piloti Propusi: {piloti_propusi} | Acceptati: {piloti_acceptati} | Ore Econ. Potential: {total_ore_propuse}h | Valoare Potentiala: {valoare_potentiala_lunara} EUR | Cheltuieli: {cheltuieli_totale:.2f} EUR\n"
        
        with open('roi_metrics.log', 'a') as f:
            f.write(log_entry)
            
        logger.info(f"SMART Metrics: {piloti_propusi} propuneri active, {total_ore_propuse}h/luna valoare operationala identificata.")
    except Exception as e:
        logger.error(f"Eroare calcul SMART ROI: {e}")

if __name__ == '__main__':
    calculate_smart_roi()
