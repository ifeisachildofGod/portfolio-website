from django.contrib import admin
from .models import Project, Product, BlogPost

# Register your models here.
admin.site.register(Project)
admin.site.register(Product)
admin.site.register(BlogPost)