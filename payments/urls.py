from django.urls import path
from .views import initiate_payment,CallBack_url

urlpatterns = [
    path('stkpush',initiate_payment.as_view()),
    path('callback',CallBack_url.as_view()),
    # path('test',)
]