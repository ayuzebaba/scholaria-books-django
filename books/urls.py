from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/books/', views.get_books, name='get_books'),
    path('api/books/create/', views.create_book, name='create_book'),
    path('api/books/<int:book_id>/update/', views.update_book, name='update_book'),
    path('api/books/<int:book_id>/delete/', views.delete_book, name='delete_book'),
]