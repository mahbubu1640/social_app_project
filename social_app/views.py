from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Post, Like, Comment, ViewHistory
from .forms import PostForm


# Home Feed 
def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'social_app/home.html', {'posts': posts})


# Create Post with images
@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'social_app/create.html', {'form': form})


# Search any Post by any word / search post with description of post
def search_posts(request):
    q = request.GET.get('q')
    if q:
        posts = Post.objects.filter(caption__icontains=q)
    else:
        posts = Post.objects.all()
    return render(request, 'social_app/search.html', {'posts': posts})


# Post Like
@login_required
def like_post(request, id):
    post = Post.objects.get(id=id)
    Like.objects.get_or_create(
        user=request.user,
        post=post
    )
    return redirect('home')


# comment of user
@login_required
def add_comment(request, id):
    post = Post.objects.get(id=id)
    text = request.POST.get('text')
    Comment.objects.create(
        user=request.user,
        post=post,
        text=text
    )
    return redirect('home')


# Recommended Post
@login_required
def recommend(request):
    user = request.user
    liked = Post.objects.filter(like__user=user)
    posts = Post.objects.exclude(
        id__in=liked
    ).order_by('-created_at')[:10]
    return render(request, 'social_app/recommend.html', {'posts': posts})

