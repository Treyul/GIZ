from django.contrib import admin
from django.urls import path
from .views import loggin,signup,Activate_Meter,Create_Meter

urlpatterns = [
   path("login",loggin.as_view()),
   path("signup",signup.as_view()),
   path("activate_meter", Activate_Meter.as_view()),
   path("create_meter", Create_Meter.as_view())
]
