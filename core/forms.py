from django import forms
from .models import Book, Author, Client,Rental


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author','description', 'cover_image', 'published_year', 'pages_count', 'stock_quantity']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['first_name', 'last_name', 'bio']


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['first_name', 'last_name', 'phone', 'email']

class RentalForm(forms.ModelForm):
    class Meta:
        model = Rental
        fields = ['book', 'client', 'rented_at']