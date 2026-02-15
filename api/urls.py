from django.urls import path
<<<<<<< HEAD
from . import views

urlpatterns = [
    # Author endpoints
    path('authors/', views.AuthorListCreateView.as_view(), name='author-list'),
    path('authors/<int:pk>/', views.AuthorDetailView.as_view(), name='author-detail'),

    # Book endpoints
    path('books/', views.BookListCreateView.as_view(), name='book-list'),
    path('books/<int:pk>/', views.BookDetailView.as_view(), name='book-detail'),
=======
from .views import home

urlpatterns = [
    path('', home, name='home'),
>>>>>>> eef5d52dc6d156862ce5c9058ea45a63f8e66171
]
