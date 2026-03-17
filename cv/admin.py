from django.contrib import admin
from .models import Experiencia, Formacion, Proyecto, MensajeContacto

admin.site.register(Experiencia)
admin.site.register(Formacion)
admin.site.register(Proyecto)
admin.site.register(MensajeContacto)