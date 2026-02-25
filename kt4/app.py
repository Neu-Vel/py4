import logging
import webbrowser
import requests
from bs4 import BeautifulSoup
from datetime import datetime

LOG_FORMAT = '%(asctime)s | %(levelname)-7s | %(message)s'
DATE_FORMAT = '%Y-%m-%d %H:%M:%S'

log_filename = f"monitor_{datetime.now().strftime('%Y%m%d_%H%M')}.log"

logging.basicConfig(
    level=logging.DEBUG,
    format=LOG_FORMAT,
    datefmt=DATE_FORMAT,
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(log_filename, encoding='utf-8')
    ]
)

logger = logging.getLogger(__name__)

url = "https://curtistea.com/catalog/s-vitaminami/relax"

logger.debug(f"мониторинг страницы: {url}")

try:
    webbrowser.open_new_tab(url)
    logger.info(f"страница открыта в браузере: {url}")
except Exception as e:
    logger.error(f"не удалось открыть браузер: {e}")

try:
    logger.debug("HTTP-запрос...")
    r = requests.get(url, timeout=12)
    r.raise_for_status()
    logger.info(f"ответ получен, код ответа: {r.status_code}")

    soup = BeautifulSoup(r.text, "html.parser")

    buy_text = soup.find(string=lambda t: t and "купить" in t.lower())
    
    if buy_text:
        logger.info("кнопка купить есть, можно покупать")
    else:
        logger.warning("кнопки купить нет, все")

except requests.RequestException as e:
    logger.error(f"ошибка при запросе страницы: {e}")
    logger.warning("не доступно")

logger.debug("конец :/")
logger.info(f"лог сохранён в: {log_filename}")