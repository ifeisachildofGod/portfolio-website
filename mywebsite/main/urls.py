from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('blog', views.blog, name='blog'),
    path('projects', views.projects, name='projects'),
    path('products', views.products, name='products'),
    path('donate', views.donate, name='donate'),
    path('support', views.support, name='support'),
    path('contact', views.contact, name='contact'),
]