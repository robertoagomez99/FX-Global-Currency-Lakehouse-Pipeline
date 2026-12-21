import pandas as pd
import json
from pathlib import Path

class TransformData:

    def __init__(self,path:str):
        self.path = path 
    def read_value(self):
        with open(self.path,'r',encoding='utf-8') as f:
            data = json.load(f)
        return data
    def transformation(self, raw_data:dict)->pd.DataFrame:
        rates = raw_data['rates']
        df = pd.DataFrame.from_dict(rates, orient='index')
        df = df.reset_index().rename(columns={'index':'date'})
        df['date']= pd.to_datetime(df['date']).astype('datetime64[ns]')
        df= df.sort_values(by='date').reset_index(drop=True)
        return df 
    def quality(self, data:pd.DataFrame)->pd.DataFrame:
        duplicated = data['date'].duplicated().sum()
        if duplicated>0:
            raise ValueError(f"Calidad de los datos fallida: Se encontraron {duplicated} fechas duplicadas ")
        nulls = data.isnull().sum().sum()
        if nulls>0:
            raise ValueError(f"Calidad de los datos fallida: Se encontraron {nulls} en las columnas")
        return data
    def save_parquet(self,df:pd.DataFrame, save:Path)->None:
        save.mkdir(parents=True,exist_ok=True)
        data = df.to_parquet(save/'fx_rates_cleaned.parquet', index=False)

path_dir = Path('/home/robertoagomez/Documentos/projects/data_engineering/FX-Global-Currency-Lakehouse-Pipeline/data/bronze/rates_2026.json')
path_silver = Path('/home/robertoagomez/Documentos/projects/data_engineering/FX-Global-Currency-Lakehouse-Pipeline/data/silver')
if __name__=='__main__':
    respuesta = TransformData(path_dir)
    data = respuesta.read_value()
    df = respuesta.transformation(data)
    data_quality = respuesta.quality(df)
    respuesta.save_parquet(df=data_quality,save=path_silver)







