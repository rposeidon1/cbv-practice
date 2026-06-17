from django.urls import path

from core import api_views

urlpatterns = [
    path("articles/", api_views.ArticleListAPIView.as_view(), name="api-article-list"),
    path("articles/<int:pk>/", api_views.ArticleDetailAPIView.as_view(), name="api-article-detail"),
]