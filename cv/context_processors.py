from .models import MensajeContacto

def mensajes_no_leidos(request):
    if request.user.is_authenticated and request.user.is_superuser:
        cantidad = MensajeContacto.objects.filter(leido=False).count()
        return {"mensajes_no_leidos": cantidad}
    return {"mensajes_no_leidos": 0}