from django.shortcuts import render
from .models import Project, Product, BlogPost

# Create your views here.
def home(request):
    return render(request, 'pages/home.html')

def blog(request):
    blog_posts = BlogPost.objects.all()
    
    return render(request, 'pages/blog.html', {"blog_posts": blog_posts})

def projects(request):
    all_projects = Project.objects.all()
    
    return render(request, 'pages/projects.html', {"projects": all_projects})

def products(request):
    all_products = Product.objects.all()
    
    return render(request, 'pages/products.html', {"products": all_products})

def donate(request):
    return render(request, 'pages/donate.html')

def support(request):
    return render(request, 'pages/support.html')

def contact(request):
    if request.method == 'POST':
        # Handle form submission here
        pass
    
    return render(request, 'pages/404.html', {"title_name": "Contact"}, status=404)
