## 1- verfiies that JSON file has everyting setup 
## 2- verfiy the Input file for activity 
## 3- verify the Input file for Holdings 
## 4- verify the spreadsheet for Activity exists 
## 5- verify the spreadsheet for Holdings exists 

##import json
import sys 
import  os  
import readConfigFile as cfg
import GSFileUtilities as utlFGS
from verifyWaterBillSub import WaterBillVerifySub
from displayComp import displayComp 
from GenUtilities import getAsList
from GenUtilities import insert_before_key

WaterBillDict = WaterBillVerifySub('List') 

WaterBillDict =  insert_before_key(WaterBillDict,'RevLin0',
                                    ['OS Files','-------------'],'Path')
WaterBillDict =  insert_before_key(WaterBillDict,'RevLin1',
                                  ['Spreadsheet Info','-------------'],'WaterBillSS')
WaterBillDict =  insert_before_key(WaterBillDict,'RevLin2',
                                  ['Revised SS Name','-------------'],'spreadsheetName')

displayComp('1-Water Bill Verify',WaterBillDict)
