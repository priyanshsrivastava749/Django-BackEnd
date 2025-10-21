from django.http import HttpResponse
from django.shortcuts import render
 
def aboutUS(request):
  return HttpResponse("Hello World!")
  
def courseDetail(request,courseid):
  return HttpResponse(courseid)

def home(request):
  data = {
    'title':'home-page',
    'first':' Very Happy Diwali To You People'
  }
  return render(request,"index.html",data)