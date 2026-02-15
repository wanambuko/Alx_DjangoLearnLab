<<<<<<< HEAD
from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Author, Book
from .serializers import AuthorSerializer, BookSerializer

# -------------------------------
# AUTHOR VIEWS
# -------------------------------

class AuthorListCreateView(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class AuthorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

# -------------------------------
# BOOK VIEWS
# -------------------------------

class BookListCreateView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
=======
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, this is my API project!")
>>>>>>> eef5d52dc6d156862ce5c9058ea45a63f8e66171
