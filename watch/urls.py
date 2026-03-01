from django.urls import path
from watch.views import *
app_name='anything'
urlpatterns=[
    path('fastrack/',fastrack,name='fastrack'),
    path('iwatch/',iwatch,name='iwatch'),
]