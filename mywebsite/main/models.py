import math
import random

from django.db import models
from django.utils.text import slugify
from markdownx.models import MarkdownxField

# Create your models here.
class BlogPost(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, null=True, blank=True)
    short_description = models.CharField(max_length=100)
    content = MarkdownxField()
    publish_date = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        
        return super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title

class Project(models.Model):
    state_choices = {
            0: 'Draft',
            1: 'In-Progress',
            2: 'Finished',
            3: 'Abandoned',
            4: 'Prototype',
            5: 'Testing'
        }
    
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, null=True, blank=True)
    description = MarkdownxField()
    cover_image = models.ImageField(upload_to='projects/')
    state = models.PositiveSmallIntegerField(choices=state_choices.items(), default=1)
    link = models.URLField(blank=True, null=True)
    
    def get_state_display(self):
        return self.state_choices.get(self.state, 'Unknown')
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        
        return super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.title} - {self.get_state_display()}"

class Product(models.Model):
    sales_suffices = [None, None, None, "k", None, None, "m", None, None, "b", None, None, "t", None, None, "q"]
    sell_terms = {
            0: ('Software', "Downloads", "Download"),
            1: ('Physical', "Sales", "Buy"),
        }
    
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=False, null=True, blank=True)
    short_description = models.CharField(max_length=100, blank=True, null=True)
    description = MarkdownxField()
    cover_image = models.ImageField(upload_to='products/')
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    category = models.PositiveSmallIntegerField(choices={k: v for k, (v, _, _) in sell_terms.items()}, default=0)
    brand_alias = models.CharField(max_length=100)
    brand_link = models.URLField(blank=True, null=True)
    purchase_link = models.URLField()
    
    def sales(self):
        # Get the amount of sales from the database
        
        return random.randint(0, 200_000_000)
    
    def abbreviate_number(self, number: int | float):
        suffix_index = int(math.log(number, 10))
        selected_suffix = next((s for s in reversed(self.sales_suffices[:suffix_index + 1]) if s is not None), None)
        selected_suffix_index = self.sales_suffices.index(selected_suffix)
        
        if selected_suffix is None:
            return str(number)
        
        characterisic_value = round(number / 10 ** selected_suffix_index, 1)
        if int(math.log(characterisic_value, 10)) > 0 or not characterisic_value % 1:
            characterisic_value = int(characterisic_value)
        
        return f"{characterisic_value}{selected_suffix}"
    
    def get_price_repr(self):
        if self.price:
            return f"₦{self.abbreviate_number(self.price)}"
        else:
            return "Free"
    
    def get_sales_repr(self):
        return self.abbreviate_number(self.sales())
    
    def get_category(self):
        return self.sell_terms[self.category][0]
    
    def get_record_type(self):
        return self.sell_terms[self.category][1]
    
    def get_purchase_type(self):
        return self.sell_terms[self.category][2]
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        
        return super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name

class SupportRequest(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return f"Support Request from {self.name} ({self.email})"

class Donation(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    message = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Donation from {self.name} ({self.email}) - ${self.amount}"

class BlogComment(models.Model):
    post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.name} on {self.post.title}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} ({self.email}) - {self.subject}"

