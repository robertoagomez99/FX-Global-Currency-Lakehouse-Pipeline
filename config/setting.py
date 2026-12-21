from pathlib import Path 
import os 
from dotenv import load_dotenv
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=BASE_DIR/'.env')

DATA_DIR = BASE_DIR /'data'
BRONZE_DIR = DATA_DIR /'bronze'
SILVER_DIR = DATA_DIR /'silver'
GOLD_DIR = DATA_DIR /'gold'
LOGS_DIR = BASE_DIR /'logs'

BRONZE_FILE = BRONZE_DIR /'rates_2026.json'
SILVER_FILE = SILVER_DIR /'fx_rates_cleaned.parquet'
GOLD_FILE = GOLD_DIR / 'fct_currency_analysis.parquet'

DB_USER = os.getenv('DB_USER')
DB_PASSWORD= os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST')
DB_DRIVER = os.getenv('DB_DRIVER')
DB_PORT = int(os.getenv('DB_PORT', 5432))
DB_TABLE = "fct_fx_daily_analysis"
DB_NAME = os.getenv('DB_NAME')

url = 'https://api.frankfurter.dev/v1/2026-06-01..2026-12-15'
params = {"base":"USD",
"symbols": "EUR,GBP,JPY,CAD,BRL"}

