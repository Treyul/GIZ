from django.shortcuts import render
from utils.models import users 
import json
from rest_framework.response import Response
from rest_framework.views import APIView
from hashlib import sha512
# Create your views here.


class login(APIView):
    
    def post(self,request):
        data = request.data
        
        username = data["username"]
        password = data["password"]
        
        user = users.objects.filter(username=username).first()
        
        if user == None:
            return Response({"message":"incorrect username or password"})
        
        if user:
            if user.authenticate(password):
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
        meter_id = data["meter"]   
        username = data["username"]
        
        hash_pass = sha512(password.encode()).hexdigest()
        user = users(username=username,email=email,is_admin=is_admin,password=hash_pass,meter_id=meter_id)

        user.save()

        return Response({"message":"user successfully created"})
    
