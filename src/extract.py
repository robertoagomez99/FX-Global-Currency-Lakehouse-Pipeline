import requests 
from pathlib import Path
import os
import json

class ExtractData:

    def __init__(self,url:str,params:dict, path:str):
        self.url = url 
        self.params = params
        self.path = path
    def info_data(self):
        response = requests.get(self.url,params=self.params)
        response.raise_for_status()
        data = response.json()
        return data 
    def save_to_bronze(self, data:dict):
        self.path.mkdir(parents=True, exist_ok=True)
        file_path = self.path / "rates_2026.json"
        with open(self.path, "w", encoding="utf-8"):
            json.dumps(data,f,indent=4)

url = 'https://api.frankfurter.dev/v1/2026-06-01..2026-12-15'
params = {"base":"USD",
"symbols": "EUR,GBP,JPY,CAD,BRL"}
path_dir = Path('/home/robertoagomez/Documentos/projects/data_engineering/FX-Global-Currency-Lakehouse-Pipeline/data/bronze')

if __name__=='__main__':
    respuesta = ExtractData(url,params, path_dir)
    print(respuesta.info_data())
    data = respuesta.info_data()
    respuesta.save_to_bronze(data)
    print(os.getcwd())