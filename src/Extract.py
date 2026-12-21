import requests 
from pathlib import Path
import os
import json

class ExtractData:

    def __init__(self,url:str,params:dict, path:str):
        self.url = url 
        self.params = params
        self.path = path
    def init_data(self):
        response = requests.get(self.url,params=self.params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data
    def save_bronze(self,data:dict):
        self.path.mkdir(parents=True,exist_ok=True)
        path_file = self.path /'rates_2026.json'
        with open(path_file,'w',encoding='utf-8') as f:
            json.dump(data,f,indent=4)

url = 'https://api.frankfurter.dev/v1/2026-06-01..2026-12-15'
params = {"base":"USD",
"symbols": "EUR,GBP,JPY,CAD,BRL"}
path_bronze = Path('/home/robertoagomez/Documentos/projects/data_engineering/FX-Global-Currency-Lakehouse-Pipeline/data/bronze')
if __name__=='__main__':
    respuesta = ExtractData(url,params,path_bronze)
    data = respuesta.init_data()
    respuesta.save_bronze(data)

