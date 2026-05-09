from django.db import models
from django.utils import timezone  # Виправлений імпорт

class Author(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    bio = models.TextField(blank=True, verbose_name="Біографія")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва книги")
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books', verbose_name="Автор")
    description = models.TextField(verbose_name="Опис")
    cover_image = models.ImageField(upload_to='book_covers/', blank=True, null=True, verbose_name="Обкладинка")
    published_year = models.PositiveIntegerField(verbose_name="Рік видання")
    pages_count = models.PositiveIntegerField(default=0, verbose_name="Кількість сторінок")
    stock_quantity = models.PositiveIntegerField(default=1, verbose_name="Кількість на складі")

    def __str__(self):
        return self.title

class Client(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    email = models.EmailField(blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Rental(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Книжка")
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Клієнт")
    rented_at = models.DateField(default=timezone.now, verbose_name="Дата видачі")
    returned_at = models.DateField(blank=True, null=True, verbose_name="Дата повернення")
    is_returned = models.BooleanField(default=False, verbose_name="Повернуто")

    def __str__(self):
        status = "Повернуто" if self.is_returned else "В оренді"
        return f"{self.client} — {self.book} ({status})"