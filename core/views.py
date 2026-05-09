from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.utils import timezone

from .models import Book, Author, Client, Rental
from .forms import BookForm, AuthorForm, ClientForm, RentalForm  # Переконайтеся, що файл forms.py створений

def book_list(request):
    query = request.GET.get('q')

    all_books = Book.objects.all()

    if query:
        from django.db.models import Q
        all_books = all_books.filter(
            Q(title__icontains=query) |
            Q(author__last_name__icontains=query)
        )

    top_authors = Author.objects.annotate(book_count=Count('books')).order_by('-book_count')[:3]

    return render(request, 'core/book_list.html', {
        'top_authors': top_authors,
        'books': all_books,
        'query': query
    })

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    recent_rentals = Rental.objects.filter(book=book).order_by('-rented_at')[:5]
    return render(request, 'core/book_detail.html', {
        'book': book,
        'recent_rentals': recent_rentals
    })

def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = BookForm()
    return render(request, 'core/book_form.html', {'form': form, 'title': 'Додати нову книгу'})

def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = BookForm(instance=book)
    return render(request, 'core/book_form.html', {'form': form, 'title': 'Редагувати книгу'})

def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect('index')
    return render(request, 'core/book_confirm_delete.html', {'book': book})


def author_list(request):
    authors = Author.objects.annotate(book_count=Count('books'))
    return render(request, 'core/author_list.html', {'authors': authors})

def author_create(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('author_list')
    else:
        form = AuthorForm()
    return render(request, 'core/author_form.html', {'form': form, 'title': 'Додати автора'})

def author_update(request, pk):
    author = get_object_or_404(Author, pk=pk)
    if request.method == "POST":
        form = AuthorForm(request.POST, instance=author)
        if form.is_valid():
            form.save()
            return redirect('author_list')
    else:
        form = AuthorForm(instance=author)
    return render(request, 'core/author_form.html', {'form': form, 'title': 'Редагувати автора'})

def author_delete(request, pk):
    author = get_object_or_404(Author, pk=pk)
    if request.method == "POST":
        author.delete()
        return redirect('author_list')
    return render(request, 'core/author_confirm_delete.html', {'author': author})


def rent_book(request):
    if request.method == "POST":
        form = RentalForm(request.POST)
        if form.is_valid():
            rental = form.save(commit=False)
            book = rental.book

            if book.stock_quantity > 0:
                book.stock_quantity -= 1
                book.save()
                rental.save()
                return redirect('rental_list')
            else:
                form.add_error('book', "Цієї книги немає в наявності!")
    else:
        form = RentalForm()
    return render(request, 'core/rental_form.html', {'form': form})


def rental_list(request):
    rentals = Rental.objects.all().order_by('is_returned', '-rented_at')
    return render(request, 'core/rental_list.html', {'rentals': rentals})


def return_book(request, pk):
    rental = get_object_or_404(Rental, pk=pk)
    if not rental.is_returned:
        book = rental.book
        book.stock_quantity += 1
        book.save()

        rental.is_returned = True
        rental.returned_at = timezone.now()
        rental.save()

    return redirect('rental_list')

def client_list(request):
    clients = Client.objects.all()
    return render(request, 'core/client_list.html', {'clients': clients})


def client_create(request):
    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('client_list')
    else:
        form = ClientForm()
    return render(request, 'core/client_form.html', {'form': form, 'title': 'Новий клієнт'})

