from django.db import models

# Create your models here.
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
    description = models.TextField()
    cover_image = models.ImageField(upload_to='static/images/projects/')
    state = models.PositiveSmallIntegerField(choices=state_choices.items(), default=1)
    link = models.URLField(blank=True, null=True)
    
    def get_state_display(self):
        return self.state_choices.get(self.state, 'Unknown')
    
    def __str__(self):
        return f"{self.title} - {self.get_state_display()}"

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    cover_image = models.ImageField(upload_to='static/images/products/')
    price = models.DecimalField(max_digits=10, decimal_places=2)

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

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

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

