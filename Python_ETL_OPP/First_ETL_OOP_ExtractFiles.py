import zipfile 
import glob, os
from pathlib import Path
import logging 
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)

class Unzipfiles:
    def __init__(self, path : str = "ZipFiles/"):
        self.path = path 
        
    def CheckDirectory(self: str) -> str:
        CheckDirectory = logger.warning("Directory is empty ") if len(os.listdir(self.path)) == 0 else logger.info("Directory is not empty")
        return CheckDirectory  
    
    def CheckFiles(self: str) -> str: 
        for file in os.listdir(self.path):
                if file.endswith(".zip"):
                    logger.info(f"{file} was found") 
                    logger.info("Finding of zip files was completed")
                else:
                    logger.info(f"{file} on this directory")

    
    def ExtractZipFiles(self: str) -> str:
        for file in os.listdir(self.path):
            try:
                with zipfile.ZipFile(self.path + file, "r") as zip_ref:
                    zip_ref.extractall(self.path)
                    logger.info(f"A {file} file was extracted")
                    logger.info("Extracing csv file from zip file was completed")
            except Exception as err:
                logger.warning(f"Error message: {err}. Thus, {file} was not processed.")
                

def main() -> None:
    CheckingFiles = Unzipfiles()
    CheckingFiles.CheckDirectory()
    CheckingFiles.CheckFiles()
    CheckingFiles.ExtractZipFiles()
        
if __name__ == "__main__":
    main()