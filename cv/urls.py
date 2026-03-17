from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("contacto/", views.contacto, name="contacto"),
    path("contacto/gracias/", views.gracias, name="gracias"),
    path("experiencia/", views.experiencia_list, name="experiencia_list"),
    path("experiencia/nueva/", views.experiencia_create, name="experiencia_create"),
    path("experiencia/<int:pk>/editar/", views.experiencia_update, name="experiencia_update"),
    path("experiencia/<int:pk>/eliminar/", views.experiencia_delete, name="experiencia_delete"),
    path("formacion/", views.formacion_list, name="formacion_list"),
    path("formacion/nueva/", views.formacion_create, name="formacion_create"),
    path("formacion/<int:pk>/editar/", views.formacion_update, name="formacion_update"),
    path("formacion/<int:pk>/eliminar/", views.formacion_delete, name="formacion_delete"),
    path("proyectos/", views.proyecto_list, name="proyecto_list"),
    path("proyectos/nuevo/", views.proyecto_create, name="proyecto_create"),
    path("proyectos/<int:pk>/editar/", views.proyecto_update, name="proyecto_update"),
    path("proyectos/<int:pk>/eliminar/", views.proyecto_delete, name="proyecto_delete"),
    path("cv/", views.cv_view, name="cv"),          # curriculum
    path("mensajes/", views.mensajes_contacto, name="mensajes_contacto"),
    path("mensajes/<int:pk>/", views.mensaje_contacto_detalle, name="mensaje_contacto_detalle"),
]