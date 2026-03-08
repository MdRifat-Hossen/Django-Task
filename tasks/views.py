from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    # work with data base
    # data transfomation work
    # data pass
    # different response return
    # main work is respons pass kora
    return HttpResponse("Well come to task managment system")
def contact(request):
    return HttpResponse("This is my phone number 017231993240")

def show_task(request):
    return HttpResponse("This is our task")