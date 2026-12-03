## 1- verfiies that JSON file has everyting setup 
## 2- verfiy the Input file for activity 
## 3- verify the Input file for Holdings 
## 4- verify the spreadsheet for Activity exists 
## 5- verify the spreadsheet for Holdings exists 

##import json-
import sys 
import  os  
from verifyWaterBillSub import WaterBillVerifySub
from GenUtilities import getAsList
from GenUtilities import insert_before_key
import readCSVFile as csvf 
from writeSpreadSheet import writeSpreadSheet
from displayComp import displayComp 

WaterBillDict = WaterBillVerifySub('List') 

Path               = WaterBillDict['Path'][1]
WaterInputFile     = WaterBillDict["WaterInputFile"][1]
WaterBillSS        = WaterBillDict["WaterBillSS"][1] 
OutputSheet        = WaterBillDict["OutputSheet"][1] 
##YearMonth          = WaterBillDict["YearMonth"][1]   
Test               = WaterBillDict["Test"][1]

WaterBillDict =  insert_before_key(WaterBillDict,'RevLin0',
                                    ['OS Files','-------------'],'Path')
WaterBillDict =  insert_before_key(WaterBillDict,'RevLin1',
                                  ['Spreadsheet Info','-------------'],'WaterBillSS')
WaterBillDict =  insert_before_key(WaterBillDict,'RevLin2',
                                  ['Revised SS Name','-------------'],'spreadsheetName')
                                   

FolderPath = Path + WaterInputFile

lista   = csvf.readCSVFile(FolderPath)

writeSpreadSheet(WaterBillSS,OutputSheet,lista)


displayComp('2- Water Bill Main',WaterBillDict)

