from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Category(models.Model):
    Category_name=models.CharField(max_length=100)
    create_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Category_name
    
    
status_choices=[
    ('draft', 'Draft'),
    ('published', 'Published'),
]



    
class Articles(models.Model):
    title=models.CharField(max_length=1000)
    slug=models.CharField(max_length=1000)
    short_description=models.TextField(max_length=10000)
    detail_description=models.TextField(max_length=100000)
    author=models.ForeignKey(to=User,on_delete=models.CASCADE)
    Category=models.ForeignKey(to=Category, on_delete=models.CASCADE)
    create_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)
    image=models.ImageField(upload_to='contentcanvas/media')
    status=models.CharField(choices=status_choices)
    is_treanding=models.BooleanField(default=False)

    def __str__(self):
        return self.title