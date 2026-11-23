from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    user_id = models.AutoField(primary_key = True,)
    email = models.EmailField(max_length=100,unique=True)
    phone_number = models. CharField(max_length = 10, unique=True, null = True , blank = True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS =['phone_number']

    def __str__(self):
        return f"userID: {self.user_id},Username:{self.username}, Email: {self.email}, Phone_number: {self.phone_number}"

class Bank_account(models.Model):
    
    account_id = models.AutoField(primary_key = True)
    account_number = models.CharField(max_length = 50 , unique=True)
    balance = models.DecimalField(max_digits=20, decimal_places=2,default = 0.00)
    user = models.ForeignKey(User, on_delete = models.PROTECT, related_name='bank_account')
    ACCOUNT_TYPES = [
        ('SAVINGS', 'Savings Account'),
        ('CURRENT', 'Current Account'),
        ('SALARY', 'Salary Account'),
        ('FIXED', 'Fixed Deposit Account'),
    ]
    account_type = models.CharField(max_length=20,choices=ACCOUNT_TYPES,default='SAVINGS')

class Transaction(models.Model):

    transaction_id = models.AutoField(primary_key=True)
    account_id = models.ForeignKey(Bank_account, on_delete=models.PROTECT, related_name='transaction')
    TRANSACTION_TYPES = [('DEPOSIT', 'Deposit'),
                        ('WITHDRAWAL' , 'Withdrawal'),
                        ('TRANSFER' , 'Transfer')
                        ]

    transaction_type= models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    amount = models.DecimalField(max_digits=20 , decimal_places=2,default=0.0)
    date =models.DateTimeField(auto_now_add=True)
    TRANSACTION_STATUS =[
        ('PENDING','Pending'),
        ('SUCCESS','Success'),
        ('FAILED','Failed'),
        ('REVERSED','Reversed'),
    ]
    status =models.CharField(max_length=20,choices=TRANSACTION_STATUS,default='PENDING')

class MoneyTransfer(models.Model):

    transfer_id = models.AutoField(primary_key=True)
    sender_account = models.ForeignKey(Bank_account,on_delete=models.PROTECT,related_name='sent_transfer')
    receiver_account=models.ForeignKey(Bank_account,on_delete=models.PROTECT,related_name='received_transfers')
    amount = models.DecimalField(max_digits=20,decimal_places=2,default=0.0)
    timestamp = models.DateTimeField(auto_now_add=True)










