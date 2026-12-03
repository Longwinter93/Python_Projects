# Python_ETL_OPP

## MAIN GOAL OF THIS PROJECT
<br />The main goal of this project is to find a zip file in the directory. 
<br />A csv file is extracted from a zip file in order to load it to database.
<br />The whole csv file is serialized into a JSON format. In this structure is loaded to database

## HOW TO RUN THIS PROJECT
<br />This project is on the isolated environment.
<br />To activate virtual environment, it is vital to run this command on the terminal:
```
Scripts/Activate.ps1
```
<br />A requirement file was created to contain all required packages to run this project in the project environment.
<br />To install all required packages, it is necessery to run this command on the terminal:
```
python -m pip install -r requirements.txt
```
<br />Finally, we need to run this command to start loading data to database from a csv file:
```
python Final_ETL_OOP.py
```