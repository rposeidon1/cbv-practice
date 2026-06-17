from django.urls import path 
from books import views

urlpatterns = [
    path("", views.AboutView.as_view(), name="about"),
    path("home/", views.BookHomeView.as_view(), name="home"),
    path("books/", views.BookListView.as_view(), name="books"),
    path("book/<int:pk>/", views.BookDetailView.as_view(), name="book"),
    path("book/create/", views.BookCreateView.as_view(), name="create-book"),
    path("book/<int:pk>/update/", views.BookUpdateView.as_view(), name="update-book"),
    path("book/<int:pk>/delete/", views.BookDeleteView.as_view(), name="delete-book"),
]