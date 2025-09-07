from django.shortcuts import render,redirect
from django .http import HttpResponse

from .models import Book
from .forms import BookForm

def homepage(request):
    context = {
        "books": Book.objects.all()
    }
    return render(request, 'book_list.html', context)

def add_book(request):
    if request.method == 'POST':
        book_form = BookForm(request.POST)
        if book_form.is_valid():
            book_form.save()
            return redirect('/')
    else:
        book_form = BookForm()
        context = {
            "form": book_form
    }
    return render(request, 'add_book.html', context)

def update(request,id):
    specific_book = Book.objects.get(id= id)
    if request.method == 'POST':
        book_form = BookForm(request.POST, instance=specific_book)
        if book_form.is_valid():
            book_form.save()
            return redirect('/')
    else:
        book_form = BookForm(instance=specific_book)
        context = {
            "form": book_form
    }
    return render(request, 'add_book.html', context)

def delete(request,id):
    specific_book = Book.objects.get(id= id)
    specific_book.delete()

    return redirect('/')