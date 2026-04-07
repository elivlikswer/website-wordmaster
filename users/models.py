from django.db import models
from django.contrib.auth.models import User
from word_cards.models import Interest
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    LANGUAGE_LEVELS = [
        ('beginner', 'Начинающий'),
        ('intermediate', 'Средний'),
        ('advanced', 'Продвинутый'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    language_level = models.CharField(max_length=20, choices=LANGUAGE_LEVELS, default='beginner')
    notification_enabled = models.BooleanField(default=False)
    interests = models.ManyToManyField(Interest, blank=True, verbose_name="Интересы")  # только это поле

    def __str__(self):
        return self.user.email

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()