from django import forms
from django.core.validators import ValidationError

from .models import Book, Category


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        # fields = '__all__'
        # fields = ['name', 'text', 'price', 'image', 'category', 'published']
        exclude = ['views']
        widgets = {
            'name': forms.TextInput(attrs={
                # 'style': 'width: 500px; padding: 10px; border-radius: 10px;'
                'class': 'form-control'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                # 'placeholder': 'Matni'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'published': forms.CheckboxInput(attrs={
                'class': 'checkbox-inline'
            })
        }

    def clean(self):
        cleaned_data = super().clean()
        price = cleaned_data.get('price')
        if price <= 0:
            raise ValidationError (" Narx 0 dan katta bo'lishi kerak")

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price <= 0:
            return ValidationError("0dan katta bo'lishi kerek")
        return price