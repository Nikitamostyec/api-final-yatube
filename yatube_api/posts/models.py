from django.contrib.auth import get_user_model
from django.db import models
from .constans import MAX_TEXT_LENTGTH

User = get_user_model()


class Post(models.Model):
    text = models.TextField()
    pub_date = models.DateTimeField('Дата публикации', auto_now_add=True)
    author = models.ForeignKey(
        User, on_delete=models.CASCADE,)
    group = models.ForeignKey(
        'Group', on_delete=models.SET_NULL,
        blank=True, null=True
    )
    image = models.ImageField(
        upload_to='posts/', null=True, blank=True)

    class Meta:
        ordering = ['-pub_date']
        default_related_name = 'posts'

    def __str__(self):
        text_preview = ((self.text[:30] + '...')
                        if len(self.text) > 30 else self.text)
        return f"Комментарий от {self.author.username}: {text_preview}"


class Comment(models.Model):
    author = models.ForeignKey(
        User, on_delete=models.CASCADE,)
    post = models.ForeignKey(
        Post, on_delete=models.CASCADE,)
    text = models.TextField()
    created = models.DateTimeField(
        'Дата добавления', auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-created']
        default_related_name = 'comments'

    def __str__(self):
        return f"Комментраий {self.author} к посту '{MAX_TEXT_LENTGTH}'"


class Group(models.Model):
    """Модель для объединения постов по группам."""

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()

    def __str__(self):
        """Строковое представлние группы."""
        return self.title


class Follow(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='follower'
    )
    following = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='following'
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'following'],
                                    name='unique_follow'),
            models.CheckConstraint(check=~models.Q(user=models.F('following')),
                                   name='prevent_self_follow')
        ]

    def __str__(self):
        return f'{self.user} подписан на {self.following}'
