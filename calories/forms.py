from django import forms
from .models import foodItems

class foodItemsForm(forms.ModelForm):
    class Meta:
        model = foodItems
        fields = ['food_name', 'calorie_count']
        widgets = {
            'food_name': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-black'
            }),
            'calorie_count': forms.NumberInput(attrs={
                'class': 'w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-black'
            }),
        }