import mysql.connector
import pandas as pd
print ("librqaries loaded")

conn = mysql.connector.connect (
    host = "localhost" , 
    user = "root",
    password = "Faraz.@12345" ,
    database = "pharmacy_db"
)
print ("connection successfull")
