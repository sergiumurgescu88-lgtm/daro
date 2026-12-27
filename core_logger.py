import logging
import colorlog
import os
from dotenv import load_dotenv

load_dotenv()

logger = colorlog.getLogger('DaRomania_Core')
handler = colorlog.StreamHandler()
handler.setFormatter(colorlog.ColoredFormatter(
    '%(log_color)s[%(asctime)s] %(levelname)s: %(message)s',
    log_colors={
        'DEBUG': 'cyan',
        'INFO': 'green',
        'WARNING': 'yellow',
        'ERROR': 'red',
        'CRITICAL': 'bold_red',
    }
))
logger.addHandler(handler)
logger.setLevel(logging.INFO)

if __name__ == '__main__':
    logger.info('Sistemul DaRomania este initializat. Resurse VPS: OK.')
    logger.info('Asteptare configurare API si pipeline B2B...')
