#create a datbase connection to a mysql database using mysql connector module
#run pip install mysql-connector-python in the terminal
#mysql is a relational database that uses tables to store data
#tables are made up of columns(fields) and rows(records)
#eachh table stores unique records about an entity(object),eg student,accountType
#to retrieve data from each table,we run a query to the database,
# for example select * from ssms.tudents - returns every record from the student table in the database named sms
#to use the mysql connector - we have to import it(import mysql.connector)
# for security erason and error handling,we also have to import the mysql.connector.errors module

#variable accesor methods
#a.public variable is accessible throughout the module i.e outside the class it has been defined in
#b.protected it is only accessible within the class it is defined in. to access it,we define a getter method
#protected method is defined by adding an single gunderscore() before the variable name
#protected variable is accessible within the class it is defined and its subclasses
#c.protected
#d.package private

import mysql.connector
from mysql.connector import errors

#atabase connection class
class DbConnect():
     _connection = None

     @classmethod
     def get_connection(cls):#cls is class variable
          
             if cls._connection is None or not cls._connection.is_connected():
                 try:
                         cls._connection = mysql.connector.connect(
                           host = 'localhost',
                           user='root',
                           password='',
                           database='uwezobank'
                         )
                         print('Database connected successfully')



                 except Exception as ex:
                   print(f'Error connecting to the database {ex}')      
                   cls._connection = None

             return cls._connection 
     @classmethod
     def get_cursor(cls):
          conn = cls.get_connection()#get the database connection
          if conn:#if conn == True
               return conn.cursor(dictionary=True)
          return None

    