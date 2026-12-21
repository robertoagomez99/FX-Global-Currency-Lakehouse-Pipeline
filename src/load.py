import pandas as pd 
from pathlib import Path
from sqlalchemy import create_engine,URL
from sqlalchemy.exc import SQLAlchemyError
from config.logger import Log
from config.setting import (
    SILVER_FILE,
    GOLD_FILE,
    DB_DRIVER,
    DB_HOST,
    DB_NAME,
    DB_PASSWORD,
    DB_PORT,
    DB_TABLE,
    DB_USER
)
logger = Log(__name__).get_logger()
class MetricsAndLoad:

    def __init__(self, path:Path, save:Path):
        self.path = path 
        self.save = save
    def read_silver(self)->pd.DataFrame:
        df = pd.read_parquet(self.path, engine='pyarrow')
        return df 
    def calculate_metrics(self,df:pd.DataFrame):
        df_gold = df.copy()
        logger.info("Se empieza con las transformaciones de los datos")
        currencies = [x for x in df_gold.columns if x!='date']

        for col in currencies:
            df_gold[f"{col}_pct_change"]= df_gold[col].pct_change()
            df_gold[f"{col}_ma7"] = df_gold[col].rolling(window=7).mean()
            df_gold[f"{col}_ma30"]= df_gold[col].rolling(window=30).mean()
            df_gold[f"{col}_vol30"]= df_gold[col].rolling(window=30).std()
        logger.info('Transformacion completada')
        return df_gold
    def save_gold(self,df_gold:pd.DataFrame):
            self.save.parent.mkdir(parents=True, exist_ok=True)
            df_gold.to_parquet(self.save, index=False)
            logger.info(f"File añadido a {self.save}")
    def connection_db(self, df_gold:pd.DataFrame):
        logger.info('Se inicia conexion con la DB')
        uri = URL.create(
            drivername=DB_DRIVER,
            database=DB_NAME,
            username=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT,
        )
        engine = create_engine(uri)
        try:
            logger.info('Se comienza con el seed a la DB')
            df_gold.to_sql(name=DB_TABLE,con=engine, if_exists='replace', index=False)
            logger.info(f"Carga exitos {len(df_gold)} en la tabla {DB_TABLE}")
        except SQLAlchemyError as e:
            logger.error(f"Se produjo un error en la conexion a la DB: {e}")
            raise

if __name__=='__main__':
    response = MetricsAndLoad(path=SILVER_FILE)
    data = response.read_silver()
    stadists = response.calculate_metrics(data)
    response.save_gold(df_gold=stadists)
    response.connection_db(stadists)



    