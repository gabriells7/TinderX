from django.db import models

class Livro(models.Model):
    titulo = models.CharField(max_length=255)
    autor = models.CharField(max_length=255, blank=True, null=True)
    ano_publicacao = models.IntegerField(blank=True, null=True)
    categoria = models.CharField(max_length=255, blank=True, null=True)

    sinopse = models.TextField(blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'livros'


class UserBook(models.Model):
    """Registra as escolhas de um usuário sobre um livro (like/dislike/save)."""
    from django.conf import settings

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    livro = models.ForeignKey(Livro, on_delete=models.CASCADE)
    liked = models.BooleanField(null=False, default=False)
    saved = models.BooleanField(null=False, default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'livro')
        ordering = ('-created_at',)

    def __str__(self):
        return f"{self.user} - {self.livro} ({'liked' if self.liked else 'disliked'})"