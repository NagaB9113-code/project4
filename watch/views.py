from django.shortcuts import render

# Create your views here.
def fastrack(requset):
    return render(requset,'fastrack.html')
def iwatch(request):
    return render(request,'iwatch.html')
