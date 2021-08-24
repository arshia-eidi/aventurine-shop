from django import forms
from .models import Product, Comment


class AddCommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('body',)
        widgets = {
            'body': forms.Textarea(attrs={'class': 'form-control height-110', 'placeholder': 'نظر خود را درباره ی این محصول بنویسید...'})
        }


class AddReplyForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('body',)
