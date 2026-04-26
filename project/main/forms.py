from django import forms
from .models import Brand, Car

class CarForm(forms.ModelForm):
    class Meta:
        model = Car

        exclude = ['views', 'created']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Nomi',
                'class': 'form-control',
            }),
            'color': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'brand': forms.Select(attrs={
                'class': 'form-control'
            })
        }
        labels = {
            'name': 'Nomi',
            'color': 'Rangi',
            'text': 'Tarif (mashina haqida)',
            'image': 'Rasmi',
            'brand': 'Brandi'
        }