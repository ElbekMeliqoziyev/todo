from django.urls import path

from .views import home, delete

urlpatterns = [
    path('',home),
    path('delete/',delete),
]