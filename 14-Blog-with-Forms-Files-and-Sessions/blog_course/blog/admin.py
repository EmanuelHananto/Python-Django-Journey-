from django.contrib import admin

from .models import Post, Author, Tag

class Posts(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ("tags","author","date")
    list_display = ("title","date","author",)

admin.site.register(Post, Posts)
admin.site.register(Author)
admin.site.register(Tag)
# Register your models here.
