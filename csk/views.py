from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>MS Dhoni is Captain of CSK</h1>')
def viceCaptain(request):
    return HttpResponse('<h1>Suresh Raina Is VS of CSK </h1>')