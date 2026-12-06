from django.urls import path

from .views import index

name='blog'

urlpatterns = [
    path('', index, name='list'),
]
