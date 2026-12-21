import pandas as pd 
from pathlib import Path
from sqlalchemy import create_engine,URL
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv
import os
class MetricsAndLoad:

    def __init__(self, path:Path):
        self.path = path 
    def read_silver(self)->pd.DataFrame:
        df = pd.read_parquet(self.path, engine='pyarrow')
        return df 
    def calculate_metrics(self,df:pd.DataFrame):
        df_gold = df.copy()
        currencies = [x for x in df_gold.columns if x!='date']
        for col in currencies:
            df_gold[f"{col}_pct_change"]= df_gold[col].pct_change()
            df_gold[f"{col}_ma7"] = df_gold[col].rolling(window=7).mean()
            df_gold[f"{col}_ma30"]= df_gold[col].rolling(window=30).mean()
            df_gold[f"{col}_vol30"]= df_gold[col].rolling(window=30).std()
        return df_gold
    def connection_db(self, df_gold:pd.DataFrame):
        load_dotenv()
        uri = URL.create(
            drivername=os.getenv('DB_DRIVER'),
            database= os.getenv('DB_NAME'),
            username=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD'),
            host=os.getenv('DB_HOST'),
            port=int(os.getenv('DB_PORT', 5432)),
        )
        engine = create_engine(uri)
        try:
            print('Started fill data')
            df_gold.to_sql(name='fct_fx_daily_analysis',con=engine, if_exists='replace', index=False)
        except SQLAlchemyError as e:
            print(f"Error {e}")
    def save_gold(self,df_gold:pd.DataFrame, path_save:Path):
        path_save.mkdir(parents=True, exist_ok=True)
        df_gold.to_parquet(path_save/'fx_rates_cleaned.parquet', index=False)

path_dir = Path('/home/robertoagomez/Documentos/projects/data_engineering/FX-Global-Currency-Lakehouse-Pipeline/data/silver/fx_rates_cleaned.parquet')
path_gold = Path('/home/robertoagomez/Documentos/projects/data_engineering/FX-Global-Currency-Lakehouse-Pipeline/data/gold')
if __name__=='__main__':
    response = MetricsAndLoad(path=path_dir)
    data = response.read_silver()
    stadists = response.calculate_metrics(data)
    response.connection_db(stadists)
    response.save_gold(df_gold=stadists, path_save=path_gold)



    