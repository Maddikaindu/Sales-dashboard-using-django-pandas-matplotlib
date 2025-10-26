from .models import SalesFile
from django import forms

class UploadForm(forms.ModelForm):
    class Meta:
        model=SalesFile
        fields=['file']