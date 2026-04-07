from django.contrib import admin
from .models import Interest, WordCard, UserProgress

@admin.register(Interest)
class InterestAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(WordCard)
class WordCardAdmin(admin.ModelAdmin):
    list_display = ('id', 'word', 'translation', 'collection')
    list_filter = ('collection', 'interests')
    search_fields = ('word', 'translation')
    filter_horizontal = ('interests',)

@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'word_card', 'is_known', 'reviewed_at')
    list_filter = ('is_known', 'user')
    search_fields = ('user__username', 'word_card__word')