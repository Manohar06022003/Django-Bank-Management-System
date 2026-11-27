from .models import User
from django import forms

class user_form(forms.ModelForm):
    confirm_password = forms.CharField()

    class Meta:
        model = User
        fields=['username','phone_number','email','password']

    def clean(self):
        cleaned_data= super().clean()
        password=cleaned_data.get("password")
        confirm_password=cleaned_data.get("confirm_password")
        if password and confirm_password:
            if password != confirm_password:
                
                self.add_error(
                    'confirm_password',
                    'Password is not matching'
                )
        
        return cleaned_data

