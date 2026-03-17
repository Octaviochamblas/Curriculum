# CV Django - OctavioChamblas.cl

Proyecto web desarrollado con **Django** para presentar un currículum vitae en formato sitio web.
Incluye páginas de inicio, curriculum, contacto y un panel interno para revisar mensajes recibidos.

## Características

* Página de inicio profesional
* Página de curriculum con:

  * experiencia laboral
  * formación académica
  * certificaciones
  * proyectos personales
* Formulario de contacto
* Almacenamiento de mensajes en base de datos
* Panel interno para revisar mensajes
* Estilos personalizados con CSS
* Autenticación para acceso a funciones administrativas

## Tecnologías utilizadas

* Python
* Django
* HTML
* CSS
* Bootstrap 5
* SQLite3

## Estructura general del proyecto

```text
cv_django/
│
├── manage.py
├── db.sqlite3
├── config/
├── cv/
├── accounts/
├── templates/
├── static/
└── .venv/
```

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/TU-USUARIO/TU-REPOSITORIO.git
cd TU-REPOSITORIO
```

### 2. Crear entorno virtual

```bash
python -m venv .venv
```

### 3. Activar entorno virtual

En **Git Bash**:

```bash
source .venv/Scripts/activate
```

En **CMD**:

```bash
.venv\Scripts\activate
```

### 4. Instalar dependencias

```bash
pip install django
```

### 5. Aplicar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear superusuario

```bash
python manage.py createsuperuser
```

### 7. Ejecutar el servidor

```bash
python manage.py runserver
```

### 8. Abrir en navegador

```text
http://127.0.0.1:8000/
```

## Páginas principales

* `/` → Inicio
* `/cv/` → Curriculum
* `/contacto/` → Formulario de contacto
* `/mensajes/` → Panel interno de mensajes
* `/admin/` → Panel de administración de Django

## Flujo básico del proyecto

Cuando un usuario visita una URL, Django revisa las rutas definidas en `urls.py`, encuentra la vista correspondiente en `views.py`, procesa la solicitud y renderiza un template HTML.
Si el usuario envía un formulario, la vista captura los datos, los guarda en la base de datos mediante un modelo y luego redirige a otra página.

## Archivos importantes

* `config/settings.py` → configuración principal del proyecto
* `config/urls.py` → rutas principales
* `cv/models.py` → modelos de experiencia, formación, proyectos y mensajes
* `cv/views.py` → lógica de las vistas
* `cv/urls.py` → rutas de la app
* `templates/` → archivos HTML
* `static/css/estilos.css` → estilos personalizados

## Autor

**Octavio Chamblas Navarrete**

Proyecto académico desarrollado con Django.

