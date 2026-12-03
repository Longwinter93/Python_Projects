import zipfile 
import glob, os, shutil
from pathlib import Path
from dataclasses import dataclass
import logging 
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)


@dataclass
class MovingDetectingFile(): 
    path: str = "ZipFiles/"
    
    def LookForCsvFile(self) -> str:
        for file in os.listdir(self.path):
            if file.endswith('.csv'):
                logger.info(f"A csv was found. It is a {file}")
                try:
                    shutil.copy(os.path.join(self.path, file), os.getcwd())
                    logger.info(f"{file} was copied to the processing directory")
                except Exception as e:
                    logger.warning(f"{file} was not copied: {e}")
    
    def DetectCsv(self) -> str:
        csvfile = []
        for file in os.listdir(os.getcwd()):
            if  file.endswith('.csv'):
                csvfile = file 

        file = str(csvfile)

        if os.path.isfile(file):
                logger.info(f"The file {file} exists in the proccessing directory.")
        else:
            raise FileNotFoundError("No csv file in the proccessing directory")  

def main() -> None:
    MovingDetectingFileInDir = MovingDetectingFile()
    MovingDetectingFileInDir.LookForCsvFile()
    MovingDetectingFileInDir.DetectCsv()
        
if __name__ == "__main__":
    main()