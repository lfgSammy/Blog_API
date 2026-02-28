from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Customuser, Blog

class CustomUserAdmin(UserAdmin):
    list_display = ('username','first_name', 'last_name', 'bio', 'profile_picture',
                     "facebook",'twitter', 'instagram' )

admin.site.register(Customuser, CustomUserAdmin)


class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_draft', 'category', 'created_at')

admin.site.register(Blog, BlogAdmin)