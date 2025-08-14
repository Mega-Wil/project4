from django.contrib import admin
from .models import User, Post

# Register your models here.
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_active', 'is_staff')
    search_fields = ('username', 'email')
    list_filter = ('is_active', 'is_staff')

class PostAdmin(admin.ModelAdmin):
    list_display = ('user__username', 'content', 'timestamp', 'likes')
    search_fields = ('user__username', 'content')
    list_filter = ('timestamp', 'likes')

admin.site.register(User, UserAdmin)
admin.site.register(Post, PostAdmin)
