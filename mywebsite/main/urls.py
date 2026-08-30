from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('blog', views.blog, name='blog'),
    path('projects', views.projects, name='projects'),
    path('products', views.products, name='products'),
    path('donate', views.donate, name='donate'),
    path('support', views.support, name='support'),
    
    path('blog/<slug:slug>/', views.blog_post_details, name='blog_post_details'),
    path('products/<slug:slug>/', views.product_details, name='product_details'),
    path('projects/<slug:slug>/', views.project_details, name='project_details'),
]

