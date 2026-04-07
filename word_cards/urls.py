from django.urls import path
from . import views

urlpatterns = [
    path('api/mark-word/', views.mark_word, name='mark_word'),
]