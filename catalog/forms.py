from django import forms
from .models import Product

FORBIDDEN_WORDS = [
    'казино',
    'биржа',
    'обман',
    'криптовалюта',
    'дешево',
    'полиция',
    'крипта',
    'бесплатно',
    'радар',
    ]

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        # Укажи нужные поля или '__all__', если нет служебных полей вроде owner
        fields = ('name', 'description', 'price', 'category', 'image')

    def clean_name(self):
        name = self.cleaned_data.get('name', '')
        for word in FORBIDDEN_WORDS:
            if word in name.lower():
                raise forms.ValidationError(f'Название не должно содержать запрещенное слово: "{word}"')
        return name

    def clean_description(self):
        description = self.cleaned_data.get('description', '')
        for word in FORBIDDEN_WORDS:
            if word in description.lower():
                raise forms.ValidationError(f'Описание не должно содержать запрещенное слово: "{word}"')
        return description

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise forms.ValidationError('Цена продукта не может быть отрицательной.')
        return price
