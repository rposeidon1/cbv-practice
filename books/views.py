from django.views.generic import View, TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import HttpResponse
from books.models import Book
from django.contrib.auth.mixins import LoginRequiredMixin

class AboutView(View):
    def get(self, request):
        return HttpResponse("About Books")

class BookHomeView(TemplateView):
    template_name = "books/home.html"

class BookListView(ListView):
    model = Book
    template_name = "books/allbooks.html"
    context_object_name = "books"

class BookDetailView(DetailView):
    model = Book
    template_name = "books/book_detail.html"
    context_object_name = "book"

class BookCreateView(LoginRequiredMixin, CreateView):
    model = Book
    fields = ["title", "author", "finished"]
    template_name = "books/book_form.html"
    success_url = reverse_lazy("books")

class BookUpdateView(LoginRequiredMixin, UpdateView):
    model = Book
    fields = ["title", "author","finished"]
    template_name = "books/book_form.html"
    success_url = reverse_lazy("books")

class BookDeleteView(LoginRequiredMixin, DeleteView):
    model = Book
    template_name = "books/book_confirm_delete.html"
    success_url = reverse_lazy("books")