from django.shortcuts import render, get_object_or_404
from .models import Project, Product, BlogPost

# Create your views here.
def home(request):
    return render(request, 'home.html')

def blog(request):
    blog_posts = BlogPost.objects.all()
    
    return render(request, 'blog/list.html', {"blog_posts": blog_posts})
def blog_post_details(request, slug):
    post = get_object_or_404(BlogPost, slug=slug)
    
    return render(request, 'blog/details.html', {"post": post})

def projects(request):
    all_projects = Project.objects.all()
    
    return render(request, 'projects/list.html', {"projects": all_projects})
def project_details(request, slug):
    project = get_object_or_404(Project, slug=slug)
    
    return render(request, 'projects/details.html', {"project": project})

def products(request):
    all_products = Product.objects.all()
    
    return render(request, 'products/list.html', {"products": all_products})
def product_details(request, slug):
    product = get_object_or_404(Product, slug=slug)
    
    return render(request, 'products/details.html', {"product": product})

def donate(request):
    return render(request, 'donate.html')

def support(request):
    return render(request, 'support.html')

def contact(request):
    if request.method == 'POST':
        # Handle form submission here
        pass
    
    return render(request, '404.html', {"title_name": "Contact"}, status=404)
