# NovaTech Solutions S.A. – Portal web con Django

Portal corporativo (Home, Empresa, Productos, Oferta del Mes, Localización, Contacto, Noticias y Clima)
desarrollado para la asignatura *Programación de Middleware y Seguridad de la Base de Datos* (UIDE).

## Ejecutar (PowerShell)
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata datos_iniciales      # productos, ofertas del mes y noticias de ejemplo
python manage.py createsuperuser               # para entrar a /admin/
$env:OPENWEATHER_API_KEY="TU_API_KEY"          # opción Clima
# Opcional: acuse de recibo por correo real (Gmail con clave de aplicación)
$env:EMAIL_HOST_USER="tucorreo@gmail.com"; $env:EMAIL_HOST_PASSWORD="clave_de_aplicacion"
python manage.py runserver
```
Abrir http://127.0.0.1:8000

## Contenido dinámico (base de datos SQLite)
| Opción | Ruta | Origen de los datos |
| --- | --- | --- |
| Productos | `/productos/` | Tabla `Producto` |
| Oferta del mes | `/oferta/` | Tabla `OfertaMes` (relacionada con `Producto`) |
| Noticias | `/noticias/` | Tabla `Noticia` (fecha, título, contenido, imagen) |
| Contacto | `/contacto/` | Tabla `Contacto` (nombre, email, mensaje) + acuse de recibo por correo |
| Clima | `/clima/` | API REST de OpenWeatherMap (la clave se lee de la variable de entorno) |

Las tablas se administran desde `/admin/`. Las imágenes están en `media/`.

## Subir por FTP (ftplib)
`subir_ftp.py` usa las variables `FTP_HOST`, `FTP_USER`, `FTP_PASS` y, opcionalmente, `FTP_PORT` y `FTP_DIR`.
