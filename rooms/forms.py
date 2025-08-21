from django import forms
# from .models import Entry
from django.contrib.auth.forms import AuthenticationForm

# class EntryForm(forms.ModelForm):
#     class Meta:
#         model = Entry
#         fields = ['player_name','bgmi_id','phone','txn_id','payment_screenshot']

#     def clean_payment_screenshot(self):
#         img = self.cleaned_data.get('payment_screenshot')
#         if img:
#             if img.size > 5 * 1024 * 1024:
#                 raise forms.ValidationError('Image must be <= 5MB')
#             if not img.content_type.lower() in ['image/jpeg','image/png','image/webp']:
#                 raise forms.ValidationError('Only JPEG/PNG/WEBP allowed')
#         return img

class LoginForm(AuthenticationForm):
    pass