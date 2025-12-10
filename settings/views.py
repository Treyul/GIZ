from django.shortcuts import render
from restframework.views import APIView
from restframework.response import Response

# Create your views here.


class User_info(APIView):
    
    def get(self, request):
        
        
        return Response()