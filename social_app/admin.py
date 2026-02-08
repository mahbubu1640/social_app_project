from django.contrib import admin

# Register your models here.
from .models import Post,Like,Comment,ViewHistory
admin.site.register(Post)
admin.site.register(Like)
admin.site.register(Comment)
admin.site.register(ViewHistory)