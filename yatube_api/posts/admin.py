from django.contrib import admin

from .models import Comment, Follow, Group, Post


class PostAdmin(admin.ModelAdmin):
    """Админ-панель для управления постами."""
    list_display = ('pk', 'text', 'pub_date', 'author', 'group')
    search_fields = ('text',)
    list_filter = ('pub_date', 'group')
    empty_value_display = '-пусто-'


class GroupAdmin(admin.ModelAdmin):
    """Админ-панель для управления группами."""
    list_display = ('pk', 'title', 'slug', 'description')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    empty_value_display = '-пусто-'


class CommentAdmin(admin.ModelAdmin):
    """Админ-панель для управления комментариями."""
    list_display = ('pk', 'post', 'author', 'text', 'created')
    search_fields = ('text', 'author__username')
    list_filter = ('created', 'author')
    empty_value_display = '-пусто-'


class FollowAdmin(admin.ModelAdmin):
    """Админ-панель для управления подписками."""
    list_display = ('pk', 'user', 'following')
    list_filter = ('user', 'following')
    search_fields = ('userusername', 'followingusername')
    empty_value_display = '-пусто-'


# Регистрация моделей в админке
admin.site.register(Post, PostAdmin)
admin.site.register(Group, GroupAdmin)
admin.site.register(Comment, CommentAdmin)
admin.site.register(Follow, FollowAdmin)
