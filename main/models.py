from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    author = models.ForeignKey('Author', on_delete=models.CASCADE, default=1)
    category = models.ManyToManyField('Category')
    is_published = models.BooleanField(default=False)
    image = models.ImageField(upload_to='book_images/', blank=True, null=True)

    def __str__(self):
        return self.title

class Category(models.Model):
    name = models.CharField(max_length=200)
    icon = models.CharField(max_length=200)

class Author(models.Model):
    name = models.CharField(max_length=200)
    bio = models.TextField()