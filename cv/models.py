from django.db import models


class Experiencia(models.Model):
    cargo = models.CharField(max_length=120)
    empresa = models.CharField(max_length=120)
    lugar = models.CharField(max_length=120, blank=True)

    fecha_inicio = models.DateField(null=True, blank=True)
    fecha_fin = models.DateField(null=True, blank=True)
    actual = models.BooleanField(default=False)

    descripcion = models.TextField(blank=True)

    class Meta:
        ordering = ["-fecha_inicio", "-id"]

    def __str__(self):
        return f"{self.cargo} - {self.empresa}"
    def descripcion_items(self):
        """
        Convierte la descripción (texto con saltos de línea) a lista de viñetas.
        Soporta:
        - líneas normales
        - líneas que empiezan con '-' o '•'
        """
        if not self.descripcion:
            return []
        items = []
        for line in self.descripcion.splitlines():
            line = line.strip()
            if not line:
                continue
            line = line.lstrip("-•").strip()
            items.append(line)
        return items

class Formacion(models.Model):
    TIPOS = (
        ("ESTUDIO", "Estudio"),
        ("CERTIFICACION", "Certificación"),
    )

    tipo = models.CharField(max_length=20, choices=TIPOS)
    titulo = models.CharField(max_length=140)
    institucion = models.CharField(max_length=140)

    fecha_inicio = models.DateField(null=True, blank=True)
    fecha_fin = models.DateField(null=True, blank=True)
    actual = models.BooleanField(default=False)

    descripcion = models.TextField(blank=True)

    class Meta:
        ordering = ["-fecha_inicio", "-id"]

    def __str__(self):
        return f"{self.titulo} - {self.institucion}"


class Proyecto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    tecnologias = models.CharField(max_length=200)
    link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.nombre


class MensajeContacto(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nombre} - {self.email}"