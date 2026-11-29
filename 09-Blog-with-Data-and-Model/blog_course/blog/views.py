from django.shortcuts import render, get_object_or_404
from .models import Post


def get_date(post):
    return post["date"]


def mainpage(request):
    latest_posts = Post.objects.all().order_by("-date")[:3]
    return render(request, "blog/index.html", {"latest": latest_posts})


def posts(request):
    all_posts = Post.objects.all().order_by("-date")
    return render(request, "blog/posts.html", {"all_posts": all_posts})


def postlists(request, slug):
    identified_post = get_object_or_404(Post, slug=slug)
    return render(request, "blog/postlists.html",
                  {"post": identified_post,
                   "post_tags": identified_post.tags.all()
                   })
