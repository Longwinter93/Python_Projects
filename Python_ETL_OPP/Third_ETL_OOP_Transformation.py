from dataclasses import dataclass
from datetime import datetime
import pandas as pd
import logging 
import os
import uuid
from sqlalchemy import exc
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)

@dataclass 
class Transformation:
    CurrentLocalTime: datetime = datetime.now().strftime('%Y%m%d_%H%M%S')

    def DataTransformation(self, file: str) -> pd.DataFrame:
        try: 
            df = pd.read_csv(file)
            df = df.iloc[:, [0, 1, 2, 3, 4, 7, 5, 6, 8, 9, 10 , 11, 12 ,13] ]
            dfcol = df.columns.tolist()
            for col in dfcol[5:7]:
                df[col] = pd.to_datetime(df[col])
            df.to_json(f"RecordSalesJson_{self.CurrentLocalTime}.json", orient="records")
            df['Unique ID'] = str(uuid.uuid4())
            df['Source'] = 'Local'
            df['Ingestion Tool'] = 'Python'
            df['Loading Time'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            df['JSON Data'] = df.apply(lambda x: x.to_json(), axis=1)
            ListOfColumnsDrop = df.columns.tolist()
            df.drop(ListOfColumnsDrop[0:14], axis=1,inplace=True)  
            logger.info("The process of the serialization of data in DataFrame was done successfully")
        except Exception as err:
            logger.warning(f"Unexpected error: {err}")
        except FileNotFoundError as err:
            logger.warning(f"Unexpected error: {err}")
        finally:
            logger.info("Data Transformation was closed")
        return df 
    
    def Serialization(file: str) -> pd.DataFrame:

        for file in os.listdir():
            if file.endswith('.csv'):
                logger.info("A csv file was found")
                try: 
                    SerializedDataFrame = Transformation().DataTransformation(file)
                except FileNotFoundError as err:
                    logger.warning("File does not exist")
                break    
            else:
                logger.info("Looking for .csv files")
        return SerializedDataFrame

    
def main() -> None:
    Trans = Transformation()
    Trans.Serialization()
if __name__ == "__main__":
    main()