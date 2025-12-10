from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
# import requests
from datetime import datetime
# Create your views here.

class initiate_payment(APIView):
    def post(self,request):
        

        url = "https://api.safaricom.co.ke/YOUR_ENDPOINT"
        payload = {
        "Password": "MTc0Mzc5YmZiMjc5ZjlhYTliZGJjZjE1OGU5N2RkNzFhNDY3Y2QyZTBjODkzMDU5YjEwZjc4ZTZiNzJhZGExZWQyYzkxOTIwMjUxMTI1MTc1MTUy",
        "BusinessShortCode": "174379",
        "Timestamp": {datetime.now().strftime("%Y%m%d%H%M%S")},
        "Amount": "1",
        "PartyA": "254708374149",
        "PartyB": "174379",
        "TransactionType": "CustomerPayBillOnline",
        "PhoneNumber": "254708374149",
        "TransactionDesc": "Test",
        "AccountReference": "Test",
        "CallBackURL": "https://mydomain.com/payments/callback/"
        }

        headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer <ACCESS_TOKEN>"
        }

        response = requests.post(url, json=payload, headers=headers)
        print(response.json())

        return Response()
    
class CallBack_url(APIView):
    
    def get(self,request):
        
        return Response()