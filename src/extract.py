import requests 
from pathlib import Path
import os
import json
from config.setting import (
    BRONZE_DIR,
    BRONZE_FILE,
    url,
    params
)
from config.logger import Log 
logger = Log(__name__).get_logger()

class ExtractData:

    def __init__(self,url:str,params:dict, path:Path):
        self.url = url 
        self.params = params
        self.path = path
    def init_data(self)->dict:
        try:
            logger.info('Empienza con el llamo de la API')
            response = requests.get(self.url,params=self.params, timeout=10)
            logger.info(f'Respuesta: {response.status_code}')
            response.raise_for_status()
            data = response.json()
            return data
        except requests.RequestException as e:
            logger.error(f"Error con la api {e}")
    def save_bronze(self,data:dict):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        with open(self.path,'w',encoding='utf-8') as f:
            json.dump(data,f,indent=4)
        logger.info(f"File guardado como JSON: {self.path}")

if __name__=='__main__':
    respuesta = ExtractData(url,params,BRONZE_FILE)
    data = respuesta.init_data()
    respuesta.save_bronze(data)

