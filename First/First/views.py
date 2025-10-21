from django.http import HttpResponse
from django.shortcuts import render
 
def aboutUS(request):
  return HttpResponse("Hello World!")
  
def courseDetail(request,courseid):
  return HttpResponse(courseid)

def home(request):
  data = {
    'title':'home-page',
    'first':' Very Happy Diwali To You People',
    'clist':['PHP','JAVA','Django'],
    'student_details':[
      {'name':'priyansh','phone':7488857952},
      {'name':'testing','phone':8210882557}
    ],
    'numbers':[1,2,3,4,5,6,7,8,9]
  }
  return render(request,"index.html",data)