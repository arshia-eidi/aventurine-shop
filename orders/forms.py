from django import forms


class ChoiceAddress(forms.Form):
    addresses = forms.ChoiceField(widget=forms.RadioSelect, choices=[])
