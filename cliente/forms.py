from django import forms
from .models import Cliente

class ClienteForm(forms.ModelForm):
    class Meta:
        model=Cliente
        fields=['nombre', 'apellido', 'telefono', 'correo', 'fecha_registro']
        labels={
            'nombre':'Nombre',
            'apellido':'Apellido',
            'telefono':'Telefono',
            'correo':'Correo',
            'fecha_registro':'Fecha de Registro',
        }
        widgets={
            'nombre':forms.TextInput(attrs={'class':'form-control'}),
            'apellido':forms.TextInput(attrs={'class':'form-control'}),
            'telefono':forms.TextInput(attrs={'class':'form-control'}),
            'correo':forms.TextInput(attrs={'class':'form-control'}),
            'fecha_registro':forms.DateInput(attrs={'class':'form-control'})
        }