from django.shortcuts import render
# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Welcome")

def home(request):
    return render(request,'pages/home.html')

# Create your views here.
