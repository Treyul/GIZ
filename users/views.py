from django.shortcuts import render
from utils.models import users, Customer_Meter
import json
from rest_framework.response import Response
from rest_framework.views import APIView
from hashlib import sha512
from django.contrib.auth import login
from django.conf import settings
from django.shortcuts import redirect

# Create your views here.


class loggin(APIView):
    
    def post(self,request):
        data = request.data
        
        username = data["username"]
        password = data["password"]
        
        user = users.objects.filter(username=username).first()
        
        if user == None:
            return Response({"message":"incorrect username or password"})
        
        if user:
            if user.authenticate(password):
                login(request, user)
                return Response({"message":"authenticated"})
            else:
                return Response({"message":"Wrong email or password"})
        return Response({"status":405,"message":"forbidden"})
    
class signup(APIView):
    
    def post(self,request):
        data = request.data
        
        email =data["email"]
        password = data["password"]
        is_admin = data["admin"]
        phone_number = data["phone"]   
        username = data["username"]
        
        # TODO catch error o data integrity
        
        hash_pass = sha512(password.encode()).hexdigest()
        user = users(username=username,email=email,is_admin=is_admin,password=hash_pass,phone_number=phone_number)

        user.save()

        return Response({"message":"user successfully created"})
    

class Activate_Meter(APIView):
    
    def post(self, request):
        
        # get the meter ID supplied
        data = request.data
        
        meter_number = data["meter_no"]
        
        # Activate meter
        if request.user.is_authenticated:
            # generate UUID
            user = request.user
            # get meter to be activated
            meter = Customer_Meter.objects.filter(Customer = user, meter_number=meter_number).first()
            
            if meter:
                meter.activated = True
                meter.save()
                return Response({"response":"success", "message":"meter activated"})
            else:
                return Response({"response":"error", "message":"invalid meter number"})
        
        # 
        else:
            # return redirect(f"{settings.LOGIN_URL}?next={request.path}")
            return Response({"message":"Cannot complete request login and try again."})
            
        return Response({"message":"Error occurred when activating meter"})

class Create_Meter(APIView):
    
    def post(self, request):
        
        # get the meter ID supplied
        data = request.data
        
        # Activate meter
        if request.user.is_authenticated:
            # generate UUID
            user = request.user
            
            # check i user is admin
            if user.is_admin:
                
                # get the detail o customer to be created a meter 
                customer_email = data["email"]
                customer_phone = data["phone"]
                customer_plan = data["plan"]
                
                Customer = users.objects.filter(email=customer_email,phone_number=customer_phone).first()
                
                if Customer:
                    
                    # create a meter 
                    meter = Customer_Meter(Customer=Customer)

                    # set the rate of sale of power
                    if customer_plan:
                        try:
                            meter.is_prepay = customer_plan
                            kwh_rate = data["rate"]
                            meter.Kwh_rate = kwh_rate
                        except KeyError:
                            return Response({"message":"Please provide energy sale rate."})
                            
                    elif not customer_plan:
                        try:
                            meter.is_prepay = customer_plan
                            time_rate = data["rate"]
                            meter.Time_rate = time_rate
                        except KeyError:
                            return Response({"message":"Please provide energy sale rate."})
                        
                    meter.save()
                    
                    return Response({"message":"Meter created successfully."})
                else:
                    return Response({"message":"Invalid Customer detail provided."})
                    
                    
            else:
                return Response({"message":"Cannot complete request login as admin and try again."})
            # get meter to be activated
            # meter = Customer_Meter.objects.filter(user = user, meter_number=meter_number).first()
            
        return Response({"message":"Error occurred when creating meter"})