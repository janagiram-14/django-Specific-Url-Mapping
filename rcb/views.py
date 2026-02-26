from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h2>King Kohil is Captain of RCB</h2>')
def viceCaptain(request):
    return HttpResponse('<h2>Rajat Patidar is viceCaptain of RCB</h2>')
