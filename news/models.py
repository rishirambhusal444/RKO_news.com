from django.db import models

# Create your models here.
from django.contrib.auth.models import User   # <-- Add this
from django.db import models

class News(models.Model):
    location = models.CharField(max_length=200)
    headline = models.CharField(max_length=255)
    subheadline = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)  # <-- add this


    def __str__(self):
        return self.headline

class NewsImage(models.Model):
    news = models.ForeignKey(News, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='news_images/')

    def __str__(self):
        return f"Image for {self.news.headline}"
