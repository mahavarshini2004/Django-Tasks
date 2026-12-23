from django.shortcuts import render,redirect
from django.http import HttpResponse

# Create your views here.

postsv = [{"Id":1,"title":"post1","content":"This is a post1"},
{"Id":2,"title":"post1","content":"This is a post1"},
{"Id":3,"title":"post1","content":"This is a post1"},
{"Id":4,"title":"post1","content":"This is a post1"},
{"Id":5 ,"title":"post1","content":"This is a post1"}
]
def home(request):
    return render(request, 'home.html')
# def about(request):
#     return HttpResponse("This is a about page")

def about(request):
    return redirect("alternatepage")
    


def alternatepage(request):
    return HttpResponse("about page is under maintanance")

#def blog(request):
    #return  render(request,'blog.html',{"page_title":"Blogs Page","posts":posts})



def blog(request):
    return render(request, 'blog.html')