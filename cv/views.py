from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required

from .models import Experiencia, Formacion, Proyecto, MensajeContacto
from .forms import ExperienciaForm, FormacionForm, ProyectoForm

def solo_admin(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("No autorizado.")
    return None

def inicio(request):

    experiencias = Experiencia.objects.all().order_by("-fecha_inicio", "-id")

    estudios = Formacion.objects.filter(tipo="ESTUDIO").order_by("-fecha_inicio")
    certificaciones = Formacion.objects.filter(tipo="CERTIFICACION").order_by("-fecha_inicio")

    proyectos = Proyecto.objects.all().order_by("-id")

    contexto = {
        "experiencias": experiencias,
        "estudios": estudios,
        "certificaciones": certificaciones,
        "proyectos": proyectos,
    }

    return render(request, "inicio.html", contexto)

def contacto(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre", "")
        email = request.POST.get("email", "")
        mensaje = request.POST.get("mensaje", "")

        MensajeContacto.objects.create(
            nombre=nombre,
            email=email,
            mensaje=mensaje
        )
        return redirect("gracias")

    return render(request, "contacto.html")


def gracias(request):
    return render(request, "gracias.html")

def cv_view(request):
    experiencias = Experiencia.objects.all()
    estudios = Formacion.objects.filter(tipo="ESTUDIO")
    certificaciones = Formacion.objects.filter(tipo="CERTIFICACION")
    proyectos = Proyecto.objects.all()

    return render(request, "cv.html", {
        "experiencias": experiencias,
        "estudios": estudios,
        "certificaciones": certificaciones,
        "proyectos": proyectos,
    })


@login_required
def experiencia_list(request):
    resp = solo_admin(request)
    if resp: return resp

    items = Experiencia.objects.all().order_by("-id")
    return render(request, "experiencia/lista.html", {"items": items})

@login_required
def experiencia_create(request):
    resp = solo_admin(request)
    if resp: return resp

    form = ExperienciaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("experiencia_list")
    return render(request, "crud/form.html", {"form": form, "titulo": "Nueva experiencia"})

@login_required
def experiencia_update(request, pk):
    resp = solo_admin(request)
    if resp: return resp

    obj = get_object_or_404(Experiencia, pk=pk)
    form = ExperienciaForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("experiencia_list")
    return render(request, "crud/form.html", {"form": form, "titulo": "Editar experiencia"})

@login_required
def experiencia_delete(request, pk):
    resp = solo_admin(request)
    if resp: return resp

    obj = get_object_or_404(Experiencia, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("experiencia_list")
    return render(request, "crud/delete.html", {"obj": obj, "volver": "experiencia_list"})


@login_required
def formacion_list(request):
    resp = solo_admin(request)
    if resp: return resp

    items = Formacion.objects.all().order_by("-id")
    return render(request, "formacion/lista.html", {"items": items})

@login_required
def formacion_create(request):
    resp = solo_admin(request)
    if resp: return resp

    form = FormacionForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("formacion_list")
    return render(request, "crud/form.html", {"form": form, "titulo": "Nueva formación"})

@login_required
def formacion_update(request, pk):
    resp = solo_admin(request)
    if resp: return resp

    obj = get_object_or_404(Formacion, pk=pk)
    form = FormacionForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("formacion_list")
    return render(request, "crud/form.html", {"form": form, "titulo": "Editar formación"})

@login_required
def formacion_delete(request, pk):
    resp = solo_admin(request)
    if resp: return resp

    obj = get_object_or_404(Formacion, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("formacion_list")
    return render(request, "crud/delete.html", {"obj": obj, "volver": "formacion_list"})


@login_required
def proyecto_list(request):
    resp = solo_admin(request)
    if resp: return resp

    items = Proyecto.objects.all().order_by("-id")
    return render(request, "proyectos/lista.html", {"items": items})

@login_required
def proyecto_create(request):
    resp = solo_admin(request)
    if resp: return resp

    form = ProyectoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("proyecto_list")
    return render(request, "crud/form.html", {"form": form, "titulo": "Nuevo proyecto"})

@login_required
def proyecto_update(request, pk):
    resp = solo_admin(request)
    if resp: return resp

    obj = get_object_or_404(Proyecto, pk=pk)
    form = ProyectoForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("proyecto_list")
    return render(request, "crud/form.html", {"form": form, "titulo": "Editar proyecto"})

@login_required
def proyecto_delete(request, pk):
    resp = solo_admin(request)
    if resp: return resp

    obj = get_object_or_404(Proyecto, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("proyecto_list")
    return render(request, "crud/delete.html", {"obj": obj, "volver": "proyecto_list"})

@login_required
def mensajes_contacto(request):
    resp = solo_admin(request)
    if resp:
        return resp

    mensajes = MensajeContacto.objects.all().order_by("-fecha")
    return render(request, "mensajes/lista.html", {"mensajes": mensajes})

@login_required
def mensaje_contacto_detalle(request, pk):
    resp = solo_admin(request)
    if resp:
        return resp

    mensaje = get_object_or_404(MensajeContacto, pk=pk)

    if not mensaje.leido:
        mensaje.leido = True
        mensaje.save()

    return render(request, "mensajes/detalle.html", {"mensaje": mensaje})