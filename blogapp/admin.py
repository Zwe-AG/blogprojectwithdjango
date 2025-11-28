from django.contrib import admin

from blogapp.models import BlogPost
# Django管理サイトにBlogPostを登録
admin.site.register(BlogPost)