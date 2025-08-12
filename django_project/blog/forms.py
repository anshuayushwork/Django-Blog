from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Comment


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['body', 'reply']
        widgets = {
            'body': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Add a comment...'}),
            'reply': forms.Select(choices=[(None, 'Select a comment to reply to')] + [(c.id, c.body) for c in Comment.objects.all()]),
        }
    