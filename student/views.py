from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    return HttpResponse("<h1>Hello, world. You're at the Home Page.</h1>")


def aboutus(request):
    return HttpResponse("Hello, world. You're at the Aboutus Page.")

def contactus(request):
    return HttpResponse("Hello, world. You're at the Contact Page.")