from django import forms
from .models import Instruction

class CompassForm(forms.ModelForm):
    class Meta:
        model = Instruction
        fields = ['direction', 'distance_nm', 'description', 'previous_instruction', 'risk_level']