from  django import forms
from .models import Product


class ProductForm(forms.ModelForm):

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

    class Meta:
        model = Product
        fields = [
             'name',
             'description',
             'image',
             'category',
             'price',
        ]


    def clean(self):
        cleaned_data = super().clean()

        for field in ['name', 'description']:
            value = cleaned_data.get(field, '')

            if value:
                text = value.casefold()
                for word in self.FORBIDDEN_WORDS:
                    if word.casefold() in text:
                        self.add_error(field, f'Запрещенное слово: {word}')

        return cleaned_data

    def clean_price(self):
        price = self.cleaned_data['price']

        if price < 0:
            raise forms.ValidationError('Цена не может быть отрицательной!')
        return price


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control',})



    def clean_image(self):
        image = self.cleaned_data.get('image')

        if image:
            max_size = 5 * 1024 * 1024
            if image.size > max_size:
                raise forms.ValidationError('Размер изображения превышает 5МБ!')

            allowed_formats = ['image/jpeg', 'image/png']
            if image.content_type not in allowed_formats:
                raise forms.ValidationError('Разрешены изображения JPEG и PNG форматов!')
        return image



