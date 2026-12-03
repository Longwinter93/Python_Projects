import sqlalchemy
from sqlalchemy import text , exc
from Fourth_ETL_OOP_Connection import Configuration
from dataclasses import dataclass
import logging 
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)

@dataclass 
class TestingData:
    SQL: str = 'SELECT TOP 10 [JSON Data] AS JSONDATA, Source, [Ingestion Tool] AS IngestionTool, [Loading Time] AS LoadingTime FROM [NewDatabase].[Sales].[SalesRecords] ORDER BY [Loading Time] DESC'
    engine: str = Configuration.GetConnection()
    
    def TestingDataInTable(self):
        try:
            with self.engine.connect() as connection:   
                result = connection.execute(text(self.SQL))
                for row in result:
                    print("JSON:", row.JSONDATA)
                    print("Source", row.Source)
                    print("Ingestion Tool", row.IngestionTool)
                    print("Loading Time:", row.LoadingTime)
        except ConnectionError as err: 
            logger.warning("A Connection was failed: {err}")
        except exc.SQLAlchemyError  as err:
            logger.warning(f"A Connection was failed: {err}")
        except NameError as err:
            logger.warning("Variable is not defined: {err}")
        except Exception as err:
            logger.warning("Another exception: {err}")
        finally:
                logger.info("Process of connection to database was closed.")
                connection.close()
                
def main() -> None:
    Test = TestingData()
    Test.TestingDataInTable()
    
if __name__ == "__main__":
    main()