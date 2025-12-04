from django.shortcuts import render
from django.http import HttpResponse
def about(request):
    return HttpResponse("hello from about us page")

# Create your views here.
