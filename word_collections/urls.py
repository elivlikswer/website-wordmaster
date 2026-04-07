from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('collections/', views.collections_list, name='collections_list'),
    path('collection/<int:collection_id>/', views.collection_detail, name='collection_detail'),
]