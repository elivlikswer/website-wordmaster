from word_collections.models import Collection

from django.db import models

from django.contrib.auth.models import User


class Interest(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="Название интереса")

    class Meta:
        verbose_name = "Интерес"
        verbose_name_plural = "Интересы"

    def __str__(self):
        return self.name

class WordCard(models.Model):
    collection = models.ForeignKey(Collection, on_delete=models.CASCADE, related_name='cards')
    word = models.CharField(max_length=100)
    translation = models.CharField(max_length=100)
    context = models.TextField(blank=True, help_text="Пример использования")
    interests = models.ManyToManyField(Interest, blank=True, related_name='word_cards', verbose_name="Темы")

    def __str__(self):
        return f"{self.word} - {self.translation}"

class UserProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progress')
    word_card = models.ForeignKey(WordCard, on_delete=models.CASCADE)
    is_known = models.BooleanField(default=False)
    reviewed_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'word_card')