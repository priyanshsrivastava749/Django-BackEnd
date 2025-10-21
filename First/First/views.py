from django.http import HttpResponse
from django.shortcuts import render
 
def aboutUS(request):
  return HttpResponse("Hello World!")
  
def courseDetail(request,courseid):
  return HttpResponse(courseid)

def home(request):
  return render(request,"index.html")