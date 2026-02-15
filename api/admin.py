from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Author, Book

# Register the Author and Book models to appear in Django admin
admin.site.register(Author)
admin.site.register(Book)
