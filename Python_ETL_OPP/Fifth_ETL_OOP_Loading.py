from dataclasses import dataclass
from Fourth_ETL_OOP_Connection import Configuration
import logging 
from Third_ETL_OOP_Transformation import Transformation
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)

@dataclass 
class Loading:

    def LoadingData():
        engine = Configuration.GetConnection() 
        schema = Configuration("schema").ConfigurationValues()
        df = Transformation().Serialization()
        logger.info("Attempt to load a table to a database: ")
        try:
            df.to_sql('SalesRecords', con=engine,schema=schema, if_exists='append', index=False) 
            logger.info("A table was loaded successfully")
        except Exception as err:
            logger.warning(f"Error was occured: {err}")
        finally:
            logger.info("Process of loading of table to database was finished")
 
 
def main() -> None:
    Loading.LoadingData() 
    
if __name__ == "__main__":
    main()        
