from django.shortcuts import render
#from django.http import HttpResponse

posts = [
    {
        'author' : 'Rupashree Roy',
        'title' : 'Blog Post 1',
        'content' : 'first post content',
        'date_posted' : 'August 18,2025'
    },
    {
        'author' : 'Rajashree Roy',
        'title' : 'Blog Post 2',
        'content' : 'second post content',
        'date_posted' : 'August 19,2025'
    }

]
# Create your views here.
def home(request):
    context = {
        'posts' : posts
    }
    return render(request,'myblog/home.html',context)
def about(request):
    return render(request,'myblog/about.html',{'title' : 'About'})
