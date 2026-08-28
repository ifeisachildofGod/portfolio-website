from django.contrib import admin
from .models import Project, Product, BlogPost


# Register your models here.
admin.site.register(Project)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    fieldsets = (
        (None, {
            "fields": (
                "name",
                "cover_image",
                "price",
                "category",
                ("brand_alias", "brand_link"),
                "purchase_link",
                "description",
            )
        }),
    )

admin.site.register(BlogPost)
