import logging 
from config.setting import LOGS_DIR

class Log:

    def __init__(self,name:str):
        self.name = name 
    def started_log(self)->logging.Logger:
        logger = logging.getLogger(self.name)
        logger.setLevel(logging.INFO)
        return logger 
    def started_handler(self,logger)->logging.Logger:
        if not logger.handlers:
            handlers = logging.StreamHandler()
            formater = logging.Formatter("%(asctime)s| %(levelname)s| %(name)s| %(message)s")
            LOGS_DIR.mkdir(parents=True, exist_ok=True)
            file_handler = logging.FileHandler(LOGS_DIR/'pipeline.log', encoding='utf-8')
            handlers.setFormatter(formater)
            file_handler.setFormatter(formater)
            logger.addHandler(handlers)
            logger.addHandler(file_handler)
            return logger
        
    def get_logger(self)->logging.Logger:
        data = self.started_log()
        logger_listo = self.started_handler(data)
        return logger_listo



