from django.shortcuts import render, get_object_or_404
from django.urls import reverse
from .models import Post
from django.http import HttpResponseRedirect, request    
from django.views.generic import ListView, DetailView
from .forms import CommentForm
from django.views import View

def get_date(post):
    return post["date"]


# def mainpage(request):
#     latest_posts = Post.objects.all().order_by("-date")[:3]
#     return render(request, "blog/index.html", {"latest": latest_posts})


class StartingPageView (ListView):
    template_name = "blog/index.html"
    model = Post
    ordering = ["-date"]
    context_object_name = "latest"

    def get_queryset(self):
        queryset= super().get_queryset()
        data = queryset[:3]
        return data

# def posts(request):
#     all_posts = Post.objects.all().order_by("-date")
#     return render(request, "blog/posts.html", {"all_posts": all_posts})

class AllPageView (ListView):
    template_name = "blog/posts.html"
    model = Post
    ordering = ["-date"]
    context_object_name = "all_posts"

# def postlists(request, slug):
#     identified_post = get_object_or_404(Post, slug=slug)
#     return render(request, "blog/postlists.html",
#                   {"post": identified_post,
#                    "post_tags": identified_post.tags.all()
#                    })

class SinglePostView(View):

    def get(self, request, slug):
        post = get_object_or_404(Post, slug=slug)
        context = {
            "post": post,
            "post_tags": post.tags.all(),
            "comment_form": CommentForm()
        }
        return render(request, "blog/postlists.html", context)


    def post(self, request, slug):
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment_form= comment_form.save(commit=False)
            comment_form.post = Post.objects.get(slug=slug)
            comment_form.save()
            return HttpResponseRedirect(reverse("postlist", args=[slug]))

        post = Post.objects.get(slug=slug)
        context = {
                    "post": post,
                    "post_tags": post.tags.all(),
                    "comment_form": CommentForm()
                }
        
        return render(request, "blog/postlists.html", context)
          
#  def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context["post_tags"] = self.object.tags.all()
#         context["comment_form"] = CommentForm()
#         return context

    # def post(self, request, slug):
    #     post = get_object_or_404(Post, slug=slug)
        
    #     comment_form = CommentForm(request.POST)
    #     if comment_form.is_valid():
    #         comment = comment_form.save(commit=False)
    #         comment.post = post
    #         comment.save()
    #         comment_form = CommentForm()
        
    #     context = {
    #         "post": post,
    #         "post_tags": post.tags.all(),
    #         "comment_form": comment_form
    #     }
    #     return render(request, self.template_name, context)

   