from django.urls import path
from mobile.views import *
app_name='anything'
urlpatterns=[
    path('mi/',mi,name='mi'),
    path('realme/',realme,name='realme'),
]