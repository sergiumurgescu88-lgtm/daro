#!/bin/bash
cd /root/daromania_project
source venv/bin/activate
echo -e "\n\033[1;36m[FAZA AUTOMATA] Pornire pipeline complet DaRomania...\033[0m"
python3 b2b_pipeline.py
python3 content_generator.py
python3 email_sender.py
python3 roi_tracker.py
python3 telegram_notifier.py
echo -e "\033[1;32m[FAZA AUTOMATA] Execuție completă cu succes.\033[0m"
