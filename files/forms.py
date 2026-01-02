from django import forms
from .models import *

class NoteForm(forms.ModelForm):
    title = forms.CharField(label="Note title", max_length=100, widget=forms.TextInput(attrs={
        'placeholder': 'Enter the title of your note...'
    }))

    description = forms.CharField(label="Description", widget=forms.Textarea(attrs={
        'placeholder': 'Write your description here'
    }))

    content = forms.CharField(label="Content", widget=forms.Textarea(attrs={
        'placeholder': 'Write your content here'
    }))

    class Meta:
        model = Note
        fields = ['title', 'description', 'content']