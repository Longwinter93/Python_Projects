import First_ETL_OOP_ExtractFiles 
import Second_ETL_OOP_CheckFilesInDir
import Third_ETL_OOP_Transformation
import Fourth_ETL_OOP_Connection
import Fifth_ETL_OOP_Loading
import Sixth_ETL_OOP_TestingData
from print_color import print



if __name__ == "__main__":
    print("=============1=============🗂️", color="black")
    First_ETL_OOP_ExtractFiles.main()
    print("=============2=============📁⇄📁", color="blue")
    Second_ETL_OOP_CheckFilesInDir.main()
    print("=============3=============🔄", color="yellow")
    Third_ETL_OOP_Transformation.main()
    print("=============4=============💻", color="cyan")
    Fourth_ETL_OOP_Connection.main()
    print("=============5=============➡️", color="magenta")
    Fifth_ETL_OOP_Loading.main()
    print("=============6=============✅", color="purple")
    Sixth_ETL_OOP_TestingData.main()
    
