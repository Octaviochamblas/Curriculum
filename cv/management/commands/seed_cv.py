from datetime import date

from django.core.management.base import BaseCommand
from cv.models import Experiencia, Formacion, Proyecto


class Command(BaseCommand):
    help = "Carga datos iniciales del CV (Experiencia, Formación y Proyectos)."

    def handle(self, *args, **options):
        # -------------------------
        # EXPERIENCIA (con fechas reales)
        # -------------------------
        experiencias = [
            {
                "cargo": "Representante de Técnico",
                "empresa": "NCH - ChemAqua",
                "lugar": "Concepción, Chile",
                "fecha_inicio": date(2025, 2, 1),
                "fecha_fin": date(2025, 7, 1),
                "actual": False,
                "descripcion": (
                    "Representante regional de venta de sistemas de tratamiento de agua\n "
                    "para Torres de enfriamiento, Chillers o Calderas."
                ),
            },
            {
                "cargo": "Working Holiday Visa",
                "empresa": "Rock Walls Melbourne",
                "lugar": "Melbourne, Australia",
                "fecha_inicio": date(2024, 1, 1),
                "fecha_fin": date(2024, 12, 1),
                "actual": False,
                "descripcion": (
                    "• Manufactura de cortes y piezas de roca\n"
                    "• Manejo de grúa horquilla\n"
                    "• Atención en venta a clientes"
                ),
            },
            {
                "cargo": "Profesor Particular",
                "empresa": "www.profesoresparticulares.cl",
                "lugar": "Concepción, Chile",
                "fecha_inicio": date(2016, 1, 1),
                "fecha_fin": None,
                "actual": True,  # si sigue activo
                "descripcion": (
                    "• Fundador de plataforma de profesores particulares\n"
                    "• Profesor en las áreas de Física, Química y Matemáticas\n"
                    "• Clases presenciales y on-line, individuales y a cursos (PreU)"
                ),
            },
            {
                "cargo": "Emprendimiento",
                "empresa": "ReComiendo Conce",
                "lugar": "Concepción, Chile",
                "fecha_inicio": date(2021, 1, 1),
                "fecha_fin": date(2022, 12, 1),
                "actual": False,
                "descripcion": (
                    "• Socio fundador Restaurante\n"
                    "• Diseño, puesta en marcha y administración del local\n"
                    "• Atención al cliente como mesero y cajero"
                ),
            },
        ]

        created_exp = 0
        for e in experiencias:
            obj, created = Experiencia.objects.get_or_create(
                cargo=e["cargo"],
                empresa=e["empresa"],
                fecha_inicio=e["fecha_inicio"],
                defaults={
                    "lugar": e["lugar"],
                    "fecha_fin": e["fecha_fin"],
                    "actual": e["actual"],
                    "descripcion": e["descripcion"],
                },
            )
            if created:
                created_exp += 1

        # -------------------------
        # FORMACIÓN (Estudios + Certificaciones)
        # -------------------------
        formaciones = [
            # Estudios
            {
                "tipo": "ESTUDIO",
                "titulo": "Ingeniería Civil Química",
                "institucion": "Universidad de Concepción",
                "fecha_inicio": date(2011, 3, 1),
                "fecha_fin": date(2016, 12, 1),
                "actual": False,
                "descripcion": "",
            },
            {
                "tipo": "ESTUDIO",
                "titulo": "Magíster en Ingeniería Industrial",
                "institucion": "Universidad de Concepción",
                "fecha_inicio": date(2016, 3, 1),
                "fecha_fin": date(2017, 12, 1),
                "actual": False,
                "descripcion": "",
            },

            # Certificaciones / cursos
            {
                "tipo": "CERTIFICACION",
                "titulo": "Google Data Analytics",
                "institucion": "Coursera",
                "fecha_inicio": date(2024, 5, 1),
                "fecha_fin": date(2024, 5, 1),
                "actual": False,
                "descripcion": "Introducción al Análisis y Visualización de Datos (Excel, SQL, Tableau, R-Studio).",
            },
            {
                "tipo": "CERTIFICACION",
                "titulo": "Google Advanced Data Analytics",
                "institucion": "Coursera",
                "fecha_inicio": date(2024, 8, 1),
                "fecha_fin": date(2024, 8, 1),
                "actual": False,
                "descripcion": "Visualizaciones y metodologías estadísticas (regresiones y modelos de aprendizaje automático) con Python.",
            },
            {
                "tipo": "CERTIFICACION",
                "titulo": "Google Project Management",
                "institucion": "Coursera",
                "fecha_inicio": date(2024, 12, 1),
                "fecha_fin": date(2024, 12, 1),
                "actual": False,
                "descripcion": "Gestión de proyectos: roles, ciclo de vida, metodologías, cultura organizacional y gestión de cambios.",
            },
            {
                "tipo": "CERTIFICACION",
                "titulo": "Desarrollo Full-Stack",
                "institucion": "SENCE",
                "fecha_inicio": date(2025, 1, 1),
                "fecha_fin": None,
                "actual": True,  # si sigue cursando
                "descripcion": "HTML, CSS, Python y uso de bases de datos en SQL y JSON.",
            },
        ]

        created_for = 0
        for f in formaciones:
            obj, created = Formacion.objects.get_or_create(
                tipo=f["tipo"],
                titulo=f["titulo"],
                institucion=f["institucion"],
                fecha_inicio=f["fecha_inicio"],
                defaults={
                    "fecha_fin": f["fecha_fin"],
                    "actual": f["actual"],
                    "descripcion": f["descripcion"],
                },
            )
            if created:
                created_for += 1

        # -------------------------
        # PROYECTOS
        # -------------------------
        proyectos = [
            {
                "nombre": "ProfesoresParticulares.cl",
                "descripcion": "Plataforma/servicio de clases particulares (Física, Química y Matemáticas).",
                "tecnologias": "Django / Python (por completar)",
                "link": "https://www.profesoresparticulares.cl",
            },
            {
                "nombre": "ReComiendo Conce",
                "descripcion": "Restaurante: diseño, puesta en marcha y administración del local.",
                "tecnologias": "Gestión / Operación / Atención al cliente",
                "link": "",
            },
        ]

        created_pro = 0
        for p in proyectos:
            obj, created = Proyecto.objects.get_or_create(
                nombre=p["nombre"],
                defaults={
                    "descripcion": p["descripcion"],
                    "tecnologias": p["tecnologias"],
                    "link": p["link"] or None,
                },
            )
            if created:
                created_pro += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed listo ✅ Experiencia: +{created_exp} | Formación: +{created_for} | Proyectos: +{created_pro}"
            )
        )