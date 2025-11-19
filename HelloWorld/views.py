from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def home(request):
       return render(request,'HelloWorld/home.html')

def chat(request):
    return render(request,'HelloWorld/chat.html')