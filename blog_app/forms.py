from django import forms # pyright: ignore[reportMissingModuleSource]
from .models import Article


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['titre', 'contenu', 'auteur', 'statut', 'image']
        widgets = {
            'titre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Entrez le titre de l\'article'
            }),
            'contenu': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Écrivez le contenu de votre article ici...'
            }),
            'auteur': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de l\'auteur'
            }),
            'statut': forms.Select(attrs={
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
        }