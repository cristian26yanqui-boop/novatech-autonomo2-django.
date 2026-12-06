from django import forms
from .models import Contacto


class ContactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = ["nombre", "email", "mensaje"]
        widgets = {
            "nombre": forms.TextInput(attrs={"placeholder": "Tu nombre"}),
            "email": forms.EmailInput(attrs={"placeholder": "tucorreo@ejemplo.com"}),
            "mensaje": forms.Textarea(attrs={"rows": 5, "placeholder": "Escribe tu mensaje"}),
        }
        labels = {"nombre": "Nombre", "email": "E-Mail", "mensaje": "Mensaje"}
