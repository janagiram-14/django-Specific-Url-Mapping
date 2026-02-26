from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h2>Hardik Pandya is Captain of MI</h2>')
def viceCaptain(request):
    return HttpResponse('<h2>Rohit is viceCaptain of MI</h2>')
