from django.urls import path
from . import views

from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('book/new/', views.book_create, name='book_create'),
    path('book/<int:pk>/edit/', views.book_update, name='book_update'),
    path('book/<int:pk>/delete/', views.book_delete, name='book_delete'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),

    path('authors/', views.author_list, name='author_list'),
    path('authors/new/', views.author_create, name='author_create'),
    path('authors/<int:pk>/edit/', views.author_update, name='author_update'),
    path('authors/<int:pk>/delete/', views.author_delete, name='author_delete'),

    path('clients/', views.client_list, name='client_list'),
    path('clients/new/', views.client_create, name='client_create'),
    path('rentals/', views.rental_list, name='rental_list'),
    path('rentals/new/', views.rent_book, name='rent_book'),
    path('rentals/<int:pk>/return/', views.return_book, name='return_book')

]