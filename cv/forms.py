from django import forms
from .models import Experiencia, Formacion, Proyecto, MensajeContacto
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
class ExperienciaForm(forms.ModelForm):
    class Meta:
        model = Experiencia
        fields = "__all__"

class FormacionForm(forms.ModelForm):
    class Meta:
        model = Formacion
        fields = "__all__"

class ProyectoForm(forms.ModelForm):
    class Meta:
        model = Proyecto
        fields = "__all__"

class ContactoForm(forms.ModelForm):
    class Meta:
        model = MensajeContacto
        fields =    ["nombre", "email", "mensaje"]

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")