import requests 
from pathlib import Path
import os
import json
from config.setting import (
    BRONZE_DIR,
    BRONZE_FILE
)
from config.logger import Log 
logger = Log(__name__).get_logger()

class ExtractData:

    def __init__(self,url:str,params:dict, path:str):
        self.url = url 
        self.params = params
        self.path = path
    def init_data(self):
        logger.info('Empienza con el llamo de la API')
        response = requests.get(self.url,params=self.params, timeout=10)
        logger.info(f'Respuesta: {response.status_code}')
        response.raise_for_status()
        data = response.json()
        return data
    def save_bronze(self,data:dict):
        BRONZE_FILE.parent.mkdir(parents=True,exist_ok=True)
        with open(BRONZE_FILE,'w',encoding='utf-8') as f:
            json.dump(data,f,indent=4)
        logger.info(f"File guardado como JSON: {BRONZE_FILE}")

url = 'https://api.frankfurter.dev/v1/2026-06-01..2026-12-15'
params = {"base":"USD",
"symbols": "EUR,GBP,JPY,CAD,BRL"}

if __name__=='__main__':
    respuesta = ExtractData(url,params,BRONZE_FILE)
    data = respuesta.init_data()
    respuesta.save_bronze(data)

