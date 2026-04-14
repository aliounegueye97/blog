from django.db import models
from django.utils import timezone
from django.urls import reverse


class Article(models.Model):
    STATUT_CHOICES = [
        ('brouillon', 'Brouillon'),
        ('publie', 'Publié'),
        ('archive', 'Archivé'),
    ]

    titre = models.CharField(max_length=200, verbose_name="Titre")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="Slug")
    contenu = models.TextField(verbose_name="Contenu")
    auteur = models.CharField(max_length=100, verbose_name="Auteur")
    date_publication = models.DateTimeField(default=timezone.now, verbose_name="Date de publication")
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    date_modification = models.DateTimeField(auto_now=True, verbose_name="Date de modification")
    statut = models.CharField(max_length=10, choices=STATUT_CHOICES, default='brouillon', verbose_name="Statut")
    image = models.ImageField(upload_to='articles/', blank=True, null=True, verbose_name="Image")

    class Meta:
        verbose_name = "Article"
        verbose_name_plural = "Articles"
        ordering = ['-date_publication']

    def __str__(self):
        return self.titre

    def get_absolute_url(self):
        return reverse('blog:article-detail', kwargs={'pk': self.pk})