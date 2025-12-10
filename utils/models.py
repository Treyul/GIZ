from django.db import models
from datetime import date
from hashlib import sha512
from django.contrib.auth.models import AbstractBaseUser,UserManager,PermissionsMixin
from datetime import datetime
# Create your models here.

class users(AbstractBaseUser,PermissionsMixin):
    
	username = models.CharField(max_length=50,unique=True,null=False)
 
	password = models.CharField(max_length=512,null=False)
 
	email = models.CharField(max_length=100,null=False)
 
	is_admin = models.BooleanField(default=False)
 
	# meter_id = models.IntegerField(unique=True,null=False)
	
	# determines the nature in which consumption is calculated timely or kwh based
	is_postpay = models.BooleanField(null=False,default=False)
 
	is_active = models.BooleanField(null=False)
	 
	USERNAME_FIELD = "username"
 
	def authenticate(self,password):
		
		hash = sha512(password.encode()).hexdigest()
		
		if hash == self.password:
			return True
		else:
			return False


class IPP_admin(models.Model):
    
    user_id = models.ForeignKey(users,on_delete=models.CASCADE)
    
    power_cost_rate = models.IntegerField(unique=False,null=False)

     
class Customer_Meter(models.Model):
    
    meter_number = models.IntegerField(unique=True)
    
    user = models.ForeignKey(users,on_delete=models.CASCADE)
    
    location = models.JSONField()
    

class payment_logs(models.Model):
    
    user_id = models.ForeignKey(users,on_delete=models.CASCADE)
    
    method = models.CharField(max_length=50, unique=False)
    
    amount = models.IntegerField(unique=False)
    
    date = models.DateTimeField(default=datetime.now)
    


class Data_logs(models.Model):
    
    meter_id = models.ForeignKey(Customer_Meter,on_delete=models.CASCADE)
    
    date = models.DateTimeField(null=False,default=datetime.now)
    
    Voltage = models.IntegerField(null=False)
    
    Current = models.IntegerField(null=False)
    

# create a sub routine to get the average consumption per day
# the records will be kept for as long as possible
# all other loging data in prtevious table to be deleted every 30 days or each dataset expries in 30day?
class data_Average_logs(models.Model):
    
    meter_id = models.ForeignKey(Customer_Meter,on_delete=models.CASCADE)
    
    date = models.DateField(null=False,default=datetime.today)
    
    Voltage = models.IntegerField(null=False)
    
    Current = models.IntegerField(null=False)