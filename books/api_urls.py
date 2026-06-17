from django.urls import path
from books import api_views

urlpatterns = [
    path("books/", api_views.BookListAPIView.as_view(), name="api-booklist"),
    path("books/<int:pk>/", api_views.BookDetailView.as_view(), name="api_bookdetail"),
]