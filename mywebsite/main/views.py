from django.shortcuts import render
from .models import Project, Product, BlogPost

# Create your views here.
def home(request):
    return render(request, 'pages/home/index.html')

def blog(request):
    blog_posts = BlogPost.objects.all()
    
    return render(request, 'pages/blog/index.html', {"blog_posts": blog_posts})

def projects(request):
    all_projects = Project.objects.all()
    
    return render(request, 'pages/projects/index.html', {"projects": all_projects})

def products(request):
    all_products = Product.objects.all()
    
    return render(request, 'pages/products/index.html', {"products": all_products})

def donate(request):
    return render(request, 'pages/donate/index.html')

def support(request):
    return render(request, 'pages/support/index.html')

def contact(request):
    return render(request, 'pages/contact/index.html')
