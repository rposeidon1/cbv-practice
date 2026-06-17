from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from core.models import Article
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin

class HomeView(TemplateView):
    template_name = "core/home.html"

class ArticleListView(ListView):
    model = Article
    template_name = "core/article_list.html"
    context_object_name = "articles"

class ArticleDetailView(DetailView):
    model = Article
    template_name = "core/article_detail.html"
    context_object_name = "article"

class ArticleCreateView(LoginRequiredMixin, CreateView):
    model = Article 
    fields = ["title", "content"]
    template_name = "core/article_form.html"
    success_url = reverse_lazy("article-list")

class ArticleUpdateView(LoginRequiredMixin, UpdateView):
    model = Article 
    fields = ["title", "content"]
    template_name = "core/article_form.html"
    success_url = reverse_lazy("article-list")

class ArticleDeleteView(LoginRequiredMixin, DeleteView):
    model = Article
    template_name = "core/article_confirm_delete.html"
    success_url = reverse_lazy("article-list")