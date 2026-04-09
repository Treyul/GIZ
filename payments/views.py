from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from dotenv import load_dotenv
import os
import base64
import requests
import json
from django.http import JsonResponse
from Crypto.Cipher import AES
import struct
from datetime import datetime


# should contain 16 caracters
AES_KEY = b'my16bytekeyhere!'

BUSINESS_CODE = "174379"
load_dotenv()

class initiate_payment(APIView):
    def post(self,request):
        Timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        
        access_token = mpesatoken()
        password_string = f"{BUSINESS_CODE}{os.getenv("passkey")}{Timestamp}"
        password_bytes = password_string.encode('utf-8')
        password_encoded = base64.b64encode(password_bytes)
        password_decoded = password_encoded.decode('utf-8')
        
        print(f"access token is {password_decoded}")
        url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
        payload = {
        "Password": password_decoded,
        "BusinessShortCode": "174379",
        "Timestamp": Timestamp,
        "Amount": "1",
        "PartyA": "254791280942",
        "PartyB": "174379",
        "TransactionType": "CustomerPayBillOnline",
        "PhoneNumber": "254791280942",
        "TransactionDesc": "Test 466",
        "AccountReference": "Test",
        "CallBackURL": "https://unreluctant-ai-exaggeratedly.ngrok-free.dev/pay/callback"
        
        }

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {access_token}"
        }

        response = requests.post(url, json=payload, headers=headers)
        print(response.json())

        return Response()
    
def mpesatoken():
    
    api_url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    
    credentials = f"{os.getenv('consumer_key')}:{os.getenv('consumer_secret')}"
    
    encoded_creds = base64.b64encode(credentials.encode()).decode()
    
    headers = {
    "Authorization": f"Basic {encoded_creds}"
    }
    
    # r = requests.get(api_url,auth=requests.auth.HTTPBasicAuth(os.getenv('consumer_key'),os.getenv("consumer_secret")))
    r = requests.get(api_url,headers=headers)
    
    response = r.json()['access_token']
    
    return response
class CallBack_url(APIView):
    
    def post(self,request):
        data = json.loads(request.body.decode("utf-8"))
        print("MPESA CALLBACK:", data)

        # Always respond with 200 OK
        return JsonResponse({
            "ResultCode": 0,
            "ResultDesc": "Accepted"
        })

        # return JsonResponse({"error": "Invalid request"}, status=400)
        
    
def authenticator():
    
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    stringencoded = f"{BUSINESS_CODE}{timestamp}"
    api_pass = base64.b64encode(b'')
    
    
def generate_token(meter_no,amount:int, transaction_id):
    
    timestamp = int(datetime.now().timestamp())
    
    pack_data = struct.pack(">HHII",meter_no,amount,transaction_id,timestamp)
    
    Reduced_pack = pack_data.ljust(16,b'\0')
    
    # encrypt 
    cipher = AES.new(AES_KEY, AES.MODE_ECB)
    encrypted = cipher.encrypt(Reduced_pack)
    
    # change encrypted bytes into numeric string
    token_number = ''.join(str(b % 10) for b in encrypted)
    
    # add checksum
    checksum = sum(int(d) for d in token_number) % 10
    
    return token_number + str(checksum)
