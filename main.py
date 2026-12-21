import time 
from config.setting import (
    BRONZE_FILE,
    GOLD_FILE,
    SILVER_FILE,
    url,
    params
)
from config.logger import Log 
from src.load import MetricsAndLoad
from src.extract import ExtractData
from src.transform import TransformData

logger = Log(__name__).get_logger()

def run_pipeline()->None:
    started_time = time.time()
    logger.info('Se comienza con el Pipeline')

    
    try:
        extract  = ExtractData(url=url,params=params,path=BRONZE_FILE)
        raw_data = extract.init_data()
        extract.save_bronze(raw_data)

        transformation = TransformData(path=BRONZE_FILE, save=SILVER_FILE)
        data = transformation.read_value()
        df = transformation.transformation(data)
        data_quality = transformation.quality(df)
        transformation.save_parquet(data_quality)

        load = MetricsAndLoad(path=SILVER_FILE, save=GOLD_FILE)
        data1 = load.read_silver()
        metrics = load.calculate_metrics(data1)
        load.save_gold(metrics)
        load.connection_db(metrics)

        elapse = time.time()-started_time

        logger.info(f"Pipeline finalizado con exito en {elapse} de tiempo")
    except Exception as e:
        logger.error(f"El pipeline se detuvo por un error {e}")

if __name__=='__main__':
    run_pipeline()



