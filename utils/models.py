from django.db import models
from datetime import date
import time
import random
from hashlib import sha512
from django.contrib.auth.models import AbstractBaseUser,UserManager,PermissionsMixin
from datetime import datetime
import shortuuid

# Create your models here.
# shortuuid.set_alphabet("0123456789")

def generate_20_digit_meter_id():
    ts = int(time.time() * 1000)      # 13-digit timestamp
    rand = random.randint(0, 9999999) # 7 random digits
    return f"{ts}{rand:07d}"

class users(AbstractBaseUser,PermissionsMixin):
    
	username = models.CharField(max_length=50,unique=True,null=False)
 
	password = models.CharField(max_length=512,null=False)
 
	email = models.CharField(max_length=100,null=False)
 
	is_admin = models.BooleanField(default=False)
 
	phone_number = models.IntegerField(null=True)
	
	# determines the nature in which False consumption is calculated timely or kwh based
	# is_postpay = models.BooleanField(null=False,default=False)  

	 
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
    
    meter_number = models.CharField(primary_key=True,max_length=20,default=generate_20_digit_meter_id,editable=False )
    
    # admin = models.ForeignKey(users,on_delete=models.CASCADE)
    
    Customer  = models.ForeignKey(users,on_delete=models.SET_NULL, null=True, blank=True)
    
    location = models.JSONField(null=True)
    
    activated = models.BooleanField(null=False, default=False);
    
    is_active = models.BooleanField(null=False, default=False)
 
    token_balance = models.FloatField(null=False, default=0.0)
    
    # is_time_based =  models.BooleanField()
    # prepay = kwh
    is_prepay = models.BooleanField(null=False, default = True)
    
    Time_rate = models.FloatField(null=False, default=0.0)
    
    Kwh_rate = models.FloatField(null=False, default=0.0)

class payment_logs(models.Model):
    
    user_id = models.ForeignKey(users,on_delete=models.CASCADE)
    
    Transaction_Id = models.CharField(null=False)
    
    method = models.CharField(max_length=50, unique=False)
    
    amount = models.IntegerField(unique=False)
    
    date = models.DateTimeField(default=datetime.now)


class Power_logs(models.Model):
    
    meter_id = models.ForeignKey(Customer_Meter,on_delete=models.CASCADE)
    
    date = models.DateTimeField(null=False,default=datetime.now)
    
    Voltage = models.FloatField(null=False)
    
    Current = models.FloatField(null=False)
    
    Power = models.FloatField(null=False)
    
class Environment_logs(models.Model):
    
    meter_id = models.ForeignKey(Customer_Meter,on_delete=models.CASCADE)
    
    date = models.DateTimeField(null=False,default=datetime.now)
    
    Temperature = models.FloatField(null=False)
    
    Humidity = models.FloatField(null=False)
    
    Pressure = models.FloatField(null=False)
    

# create a sub routine to get the average consumption per day
# the records will be kept for as long as possible
# all other loging data in prtevious table to be deleted every 30 days or each dataset expries in 30day?
class data_Average_logs(models.Model):
    
    meter_id = models.ForeignKey(Customer_Meter,on_delete=models.CASCADE)
    
    date = models.DateField(null=False,default=datetime.today)
    
    Voltage = models.IntegerField(null=False)
    
    Current = models.IntegerField(null=False)
    
    
class Error_logs(models.Model):
    
    meter_id = models.ForeignKey(Customer_Meter,on_delete=models.CASCADE)
    
    date = models.DateField(null=False,default=datetime.today)
    
    Error_code = models.IntegerField(null=False)
    
    Error_message = models.IntegerField(null=False)