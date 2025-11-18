from django.urls import path

from .views import home, delete, add

urlpatterns = [
    path('',home),
    path('delete/<int:id>/',delete),
    path('add',add)
]