from django.urls import path
from rcb.views import *
app_name='Nothing'
urlpatterns=[
    path('captain/',captain,name='captain'),
    path('viceCaptain/',viceCaptain,name='viceCaptain')
]