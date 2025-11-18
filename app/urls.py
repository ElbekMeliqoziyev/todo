from django.urls import path

from .views import home, delete, add, edit

urlpatterns = [
    path('',home),
    path('delete/<int:id>/',delete),
    path('add/',add, name='add'),
    path('edit/<int:id>/',edit, name='edit')

]