from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def aa(request):
    return HttpResponse('qalay')

def ss(request):
    return HttpResponse('salom')

def dd(request):
    return HttpResponse('hello')