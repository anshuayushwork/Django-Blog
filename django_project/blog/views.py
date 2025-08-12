from django.shortcuts import render,get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import Post, Comment
from django.urls import reverse_lazy,reverse
from django.http import HttpResponseRedirect
from django.views import View
from django.contrib import messages

# def LikeView(request,pk):
#     post=get_object_or_404(post,id=request.POST.get('post_id'))
#     post.likes.add(request.user) 
#     return HttpResponseRedirect(reverse('post-detail',args=[pk]))



def LikeView(request, pk):
    post = get_object_or_404(Post, id=request.POST.get('post_id'))
    
    if request.user in post.likes.all():
        post.likes.remove(request.user)  # Unlike
    else:
        post.likes.add(request.user)     # Like

    return redirect('blog-home')

# class CommentView(View):
#     def post(self, request, *args, **kwargs):
#         post = kwargs.get('id')
#         comment = 


def add_comment(request, post_id):
    if request.method == 'POST' and request.user.is_authenticated:
        comment = request.POST.get('comment')
        comment_post = Post.objects.get(id=int(post_id))
        Comment.objects.create(post=comment_post, body=comment, added_by=request.user)
        messages.success(request, "Comment added sucssfully!!")
    else:
        messages.warning(request, f"Somthing Went Wrong!! {request.method}")
    return redirect("post-detail", post_id)
        

def home(request):
    context = {
        'posts': Post.objects.all()
    }
    return render(request, 'blog/home.html', context)


class PostListView(ListView):
    model = Post
    template_name = 'blog/home.html'  # <app>/<model>_<viewtype>.html
    context_object_name = 'posts'
    ordering = ['-date_posted']
    # fields=['total_likes']

    # stuff=get_object_or_404(Post,id=self.kwargs['pk'])
    # total_likes=stuff.total_likes()





class PostDetailView(View):
    template_name = "blog/post_detail.html"
    def get(self, request, *args, **kwargs):
        post_id = kwargs.get('pk')
        post = Post.objects.get(id=int(post_id))
        comments = Comment.objects.filter(post=post).order_by("-date_added")

        context = {
            "comments": comments,
            "post": post
        }
        return render(request, self.template_name,context)


    


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    fields = ['title', 'content']

   
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    fields = ['title', 'content']

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        return False


class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    success_url = '/'

    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        return False


def about(request):
    return render(request, 'blog/about.html', {'title': 'About'})