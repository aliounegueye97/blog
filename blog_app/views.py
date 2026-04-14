from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Article
from .forms import ArticleForm


class ArticleListView(ListView):
    model = Article
    template_name = 'blog/article_list.html'
    context_object_name = 'articles'
    paginate_by = 6
    
    def get_queryset(self):
        return Article.objects.filter(statut='publie')


class ArticleDetailView(DetailView):
    model = Article
    template_name = 'blog/article_detail.html'
    context_object_name = 'article'
    
    def get_queryset(self):
        return Article.objects.filter(statut='publie')


class ArticleCreateView(CreateView):
    model = Article
    form_class = ArticleForm
    template_name = 'blog/article_form.html'
    success_url = reverse_lazy('blog:article-list')
    
    def form_valid(self, form):
        messages.success(self.request, 'L\'article a été créé avec succès.')
        return super().form_valid(form)


class ArticleUpdateView(UpdateView):
    model = Article
    form_class = ArticleForm
    template_name = 'blog/article_form.html'
    success_url = reverse_lazy('blog:article-list')
    
    def form_valid(self, form):
        messages.success(self.request, 'L\'article a été modifié avec succès.')
        return super().form_valid(form)


class ArticleDeleteView(DeleteView):
    model = Article
    template_name = 'blog/article_confirm_delete.html'
    success_url = reverse_lazy('blog:article-list')
    context_object_name = 'article'
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'L\'article a été supprimé avec succès.')
        return super().delete(request, *args, **kwargs)