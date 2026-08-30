from django.contrib import admin
from markdownx.admin import MarkdownxModelAdmin
from .models import Project, Product, BlogPost


# Register your models here.
@admin.register(Project)
class ProjectAdmin(MarkdownxModelAdmin):
    fieldsets = (
        (None, {
            "fields": (
                ("title", "slug"),
                "description",
                "cover_image",
                ("state", "link"),
            )
        }),
    )

@admin.register(Product)
class ProductAdmin(MarkdownxModelAdmin):
    fieldsets = (
        (None, {
            "fields": (
                ("name", "slug"),
                "short_description",
                "description",
                "cover_image",
                "price",
                "category",
                ("brand_alias", "brand_link"),
                "purchase_link",
            )
        }),
    )

@admin.register(BlogPost)
class BlogPostAdmin(MarkdownxModelAdmin):
    fieldsets = (
        (None, {
            "fields": (
                ("title", "slug"),
                "short_description",
                "content",
            )
        }),
    )
