from django import forms
from .models import City


class CityForm(forms.ModelForm):
    class Meta:
        model = City
        fields = ['name', 'country']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Наприклад: Kyiv'}),
            'country': forms.TextInput(attrs={'placeholder': 'Опційно'}),
        }