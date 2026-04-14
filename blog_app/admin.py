from django.contrib import admin
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('titre', 'auteur', 'date_publication', 'statut', 'date_creation')
    list_filter = ('statut', 'auteur', 'date_publication')
    search_fields = ('titre', 'contenu', 'auteur')
    list_editable = ('statut',)
    readonly_fields = ('date_creation', 'date_modification')
    date_hierarchy = 'date_publication'
    ordering = ('-date_publication',)
    
    fieldsets = (
        ('Informations principales', {
            'fields': ('titre', 'slug', 'auteur', 'statut')
        }),
        ('Contenu', {
            'fields': ('contenu', 'image')
        }),
        ('Dates', {
            'fields': ('date_publication', 'date_creation', 'date_modification'),
            'classes': ('collapse',)
        }),
    )
    
    prepopulated_fields = {'slug': ('titre',)}