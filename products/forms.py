from django import forms
from .models import Product, Comment, Question, Answer


class AddCommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('body',)
        widgets = {
            'body': forms.Textarea(attrs={'class': 'form-control height-110', 'placeholder': 'نظر خود را درباره ی این محصول بنویسید...'})
        }


class AddQuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ('question',)
        widgets = {
            'question': forms.Textarea(attrs={'class': 'form-control height-110', 'placeholder': 'سوال خود را بپرسید'})
        }


class AddAnswerForm(forms.ModelForm):
    class Meta:
        model = Answer
        fields = ('answer',)
        widgets = {
            'answer': forms.Textarea(attrs={'class': 'form-control height-110', 'placeholder': 'پاسخ خود را بنویسید'})
        }
