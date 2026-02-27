from django.urls import path
from .views import create_message


urlpatterns = [
    path('create-message/', create_message),                
    path('create-message/<int:message_id>/', create_message),  
]
