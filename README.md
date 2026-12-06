# NovaTech Solutions – Aprendizaje Autónomo 2 (Django)

## Ejecutar (PowerShell)
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
$env:OPENWEATHER_API_KEY="TU_API_KEY"      # Paso 2 (clima)
# Opcional: enviar el acuse de recibo por correo real (Gmail con clave de aplicación)
$env:EMAIL_HOST_USER="tucorreo@gmail.com"; $env:EMAIL_HOST_PASSWORD="clave_de_aplicacion"
python manage.py runserver
```
Abrir http://127.0.0.1:8000

- Contacto: `/contacto/` guarda en la tabla `Contacto` y envía el acuse de recibo.
- Clima: `/clima/` (botón "Consultar clima").
- Admin: `python manage.py createsuperuser` y entrar a `/admin/` para ver los mensajes.
- Subir por FTP: `subir_ftp.py` (variables `FTP_HOST`, `FTP_USER`, `FTP_PASS`).
