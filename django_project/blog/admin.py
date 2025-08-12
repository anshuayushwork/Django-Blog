from django.contrib import admin
from .models import Post,Comment

# Register your models here.

admin.site.register(Post)
admin.site.register(Comment)

# This code registers the Post model with the Django admin site, allowing it to be managed through the admin interface.
# The admin interface provides a user-friendly way to create, read, update, and delete instances of the Post model.