from django.urls import path
from .views import (
    AuthorListCreateView,
    AuthorDetailView,
    BookListCreateView,
    BookDetailView
)

urlpatterns = [
    # Author URLs
    path('authors/', AuthorListCreateView.as_view(), name='author-list-create'),
    path('authors/<int:pk>/', AuthorDetailView.as_view(), name='author-detail'),

    # Book URLs
    path('books/', BookListCreateView.as_view(), name='book-list-create'),
    path('books/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
]
