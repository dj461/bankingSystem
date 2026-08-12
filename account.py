#to connect to the database,we have to import the database connection
import random
import string

from databaseConnection import DbConnect

class Account():#represents a bank account and all its activities (open,deposit,balance,queries)
    #define the constructor
    '''a constructor is a special method called when a new object is instantiated /created from a class
    '''
    def __init__(self,acc_id,acc_number,acc_type,balance,is_active):
        self.acc_id = acc_id
        self.acc_number = acc_number
        self.acc_type = acc_type
        self.balance = balance
        self.is_active = is_active


        def __str__(self):
            status = "ACTIVE" if self.is_active else "CLOSED"
            return(f'[is_active] {self.acc_number}) |'
                   #return the account number and the account tyoe and the balance
                   f'(self.acc_type.upper())| KES {self.balance}')

#method to generate the account number
#we create a static method to generate the account number 
#since it does not depend on the instance/object of the class

@staticmethod
def gen_acc_number():
    return 'UWZB' + ''.join(random.choices(string.digits,k=9))

#method to open an account
@classmethod
def open_acc(cls,user_id,acc_type,balance):
    cursor = DbConnect.get_cursor()
    conn = DbConnect.get_connection()
    acc_number = cls.gen_acc_number()
    balance = 500
    #storing the account details into the database
    #due to risks of errors(human or system,have this in a try..except block)
    try:
        cursor.execute('insert into ACCOUNT(userid,acc_num,acc_type,balance)'\
        'values(%,%,%,%)'),(user_id,acc_number,acc_type,balance)
        #write to database table
        conn.commit()
        print(f'{acc_type.capitalize()} opened successfully. Account number is {acc_number}')
    except Exception as ex:
        print(f'Error opening {acc_type} account {ex}')    
