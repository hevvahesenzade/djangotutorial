from django import forms
from .models import Blog

class BlogForm(forms.ModelForm):
    class Meta:
        model=Blog
        fields=['title','description']
        labels={
            'title': 'basliq',
            'description': 'mezmun',
        
        }
        widgets={
            'title': forms.TextInput(attrs={'class': 'form-control','placeholder':'basliq'}),
            'title': forms.Textarea(attrs={'class': 'form-control','placeholder':'mezmun'}),
        }