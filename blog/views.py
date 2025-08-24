from django.shortcuts import render, redirect
from .models import Blog, Category
from .forms import BlogForm

def home(request):
    """Home page displaying 3 most recent blogs"""
    blogs = Blog.objects.all()[:3]  # Changed variable name to match template
    return render(request, 'blog/home.html', {'blogs': blogs})

def all_blogs(request):
    """Page displaying all blogs"""
    blogs = Blog.objects.all()
    categories = Category.objects.all()
    return render(request, 'blog/all_blogs.html', {
        'blogs': blogs,
        'categories': categories
    })

def create_blog(request):  # Changed function name to match URL
    """Create a new blog"""
    if request.method == "POST": 
        form = BlogForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('home')  # Redirect to home after successful creation
    else:
        form = BlogForm()
    return render(request, "blog/create_blog.html", {'form': form})