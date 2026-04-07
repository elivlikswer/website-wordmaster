from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('word_collections.urls')),   # содержит welcome (/) и collections/
    path('', include('users.urls')),              # теперь содержит profile/, login/, signup/
    path('word-cards/', include('word_cards.urls')),
]