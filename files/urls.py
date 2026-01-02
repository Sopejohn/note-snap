from django.contrib import admin
from django.urls import path, include
from files import views as views

urlpatterns = [
    path('notes/', views.notes, name='notes'),
    path('create/', views.create, name='create'),
    path('edit/<int:pk>', views.edit, name='edit'),
    path('delete/<int:pk>', views.delete, name='delete'),
    path('download/<int:pk>', views.download, name='download')
]