from django.urls import path
from . import views

urlpatterns = [
    path('browse/', views.swipe, name='browse'),
    path('api/choice/', views.choice, name='book_choice'),
    path('my-books/', views.my_books, name='my_books'),
    path('books/<int:pk>/', views.detail, name='detail'),
    path('recommend/', views.recommend, name='recommend'),
]
