from django import forms
from myapp.models import *

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = DepartmentModel
        fields = '__all__'


class InfoForm(forms.ModelForm):
    class Meta:
        model = InfoModel 
        fields = '__all__'  



