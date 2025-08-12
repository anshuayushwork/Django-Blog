from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.urls import reverse
from ckeditor.fields import RichTextField

class Post(models.Model):
    title = models.CharField(max_length=100)
    # content = models.TextField()
    content=RichTextField(blank=True,null=True)
    date_posted = models.DateTimeField(default=timezone.now)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    likes=models.ManyToManyField(User,related_name='blog_posts')
    

    def total_likes(self):
        return self.likes.count()
    

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('post-detail', kwargs={'pk': self.pk})

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    reply = models.ForeignKey("self", null=True, blank=True, on_delete=models.CASCADE, related_name='replies')
    body = models.TextField()
    added_by = models.ForeignKey(User, null=True, on_delete=models.CASCADE, related_name='user_comments')
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comment on {self.post}'

    class Meta:
        ordering = ['date_added']

