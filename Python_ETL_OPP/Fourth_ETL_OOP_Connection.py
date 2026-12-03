from dataclasses import dataclass
import os 
import sqlalchemy
from dotenv import load_dotenv
import logging 
from sqlalchemy import exc
import logging 
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)

load_dotenv()


@dataclass
class Configuration:
    name: str

    def ConfigurationValues(self):
        value = os.getenv(self.name)
        if not value:
            raise ValueError(f"Missing required configuration values: {self.name}")
        return value

    def GetConnection():
        server = Configuration("server").ConfigurationValues()
        database = Configuration("database").ConfigurationValues()
        driver = Configuration("driver").ConfigurationValues()
        schema = Configuration("schema").ConfigurationValues()
        trusted_connection = Configuration("trusted_connection").ConfigurationValues()
        url = f"mssql+pyodbc://{server}/{database}?trusted_connection={trusted_connection}&driver={driver}"
        engine = sqlalchemy.create_engine(url)
        logger.info("Getting connection to MSSQL using SQLALCHEMY")
        return engine
    
    def ConnectionToMSSQL():
        database = Configuration("database").ConfigurationValues()
        engine = Configuration.GetConnection()
        logger.info("Attempt to connect to a database: ")
        try: 
            engine 
            logger.info(f"Connection to database {database} was successfully done.")
        except exc.SQLAlchemyError  as err:
            logger.warning(f"A Connection was failed: {err}")
        finally:
            logger.info("Process of connecting to database was finished")
            
def main() -> None: 
    Config = Configuration
    Config.GetConnection()
    Config.ConnectionToMSSQL()
    
if __name__ == "__main__":
    main()        