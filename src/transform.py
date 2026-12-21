import pandas as pd
import json
from pathlib import Path
from config.setting import (
    SILVER_FILE,
    BRONZE_FILE
)
from config.logger import Log
logger = Log(__name__).get_logger()
class TransformData:

    def __init__(self,path:Path, save:Path):
        self.path = path 
        self.save = save
    def read_value(self):
        logger.info(f'Se empieza a leer el archivo {self.path}')
        with open(self.path,'r',encoding='utf-8') as f:
            data = json.load(f)
        return data
    def transformation(self, raw_data:dict)->pd.DataFrame:
        rates = raw_data['rates']
        logger.info('Se comienza con la transformacion a dataframe')
        df = pd.DataFrame.from_dict(rates, orient='index')
        df = df.reset_index().rename(columns={'index':'date'})
        df['date']= pd.to_datetime(df['date']).astype('datetime64[ns]')
        df= df.sort_values(by='date').reset_index(drop=True)
        return df 
    def quality(self, data:pd.DataFrame)->pd.DataFrame:
        duplicated = data['date'].duplicated().sum()
        if duplicated>0:
            logger.error(f'Error ya que hay duplicidad en los datos y se encontraron {duplicated}')
            raise ValueError(f"Calidad de los datos fallida: Se encontraron {duplicated} fechas duplicadas ")
        nulls = data.isnull().sum().sum()
        if nulls>0:
            logger.error(f"Error ya que se encontraron nulos: {nulls}")
            raise ValueError(f"Calidad de los datos fallida: Se encontraron {nulls} en las columnas")
        logger.info(f'Validacion de datos superadas')
        return data
    def save_parquet(self,df:pd.DataFrame)->None:
        self.save.parent.mkdir(parents=True,exist_ok=True)
        df.to_parquet(self.save, index=False)
        logger.info(f'Se guardo el file como parquet en {self.save}')
if __name__=='__main__':
    respuesta = TransformData(BRONZE_FILE)
    data = respuesta.read_value()
    df = respuesta.transformation(data)
    data_quality = respuesta.quality(df)
    respuesta.save_parquet(df=data_quality)







