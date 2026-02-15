from django.db import models

<<<<<<< HEAD
# Author model stores information about book authors
class Author(models.Model):
    # Stores the author's name
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


# Book model stores information about books
class Book(models.Model):
    # Stores the title of the book
    title = models.CharField(max_length=255)

    # Stores the year the book was published
    publication_year = models.IntegerField()

    # ForeignKey creates a one-to-many relationship:
    # One author can have many books
    author = models.ForeignKey(
        Author,
        related_name="books",
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.title
=======
# Create your models here.
>>>>>>> eef5d52dc6d156862ce5c9058ea45a63f8e66171
