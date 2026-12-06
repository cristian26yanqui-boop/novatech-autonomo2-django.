import requests
from django.conf import settings
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import render

from .forms import ContactoForm

PRODUCTOS = [
    {"sku": "NV-LAP-001", "categoria": "Portátiles", "nombre": "Workstation NovaBook Pro 16", "precio": 1850.00, "stock": 12},
    {"sku": "NV-MON-002", "categoria": "Monitores", "nombre": "Monitor Curvo UltraWide 34", "precio": 540.00, "stock": 18},
    {"sku": "NV-NET-003", "categoria": "Redes", "nombre": "Router Empresarial AX6000", "precio": 320.00, "stock": 25},
]

NOTICIAS = [
    {"fecha": "01/12/2026", "titulo": "NovaTech abre su nueva sucursal en Quito norte",
     "texto": "Ampliamos nuestra atención para ofrecer soporte técnico más cercano a nuestros clientes."},
    {"fecha": "20/11/2026", "titulo": "Nuevo servicio de auditoría de seguridad de bases de datos",
     "texto": "Evaluamos permisos, cifrado y respaldos para proteger la información de tu empresa."},
    {"fecha": "05/11/2026", "titulo": "Alianza con fabricantes de redes empresariales",
     "texto": "Más equipos con garantía extendida para proyectos corporativos."},
]


def home(request):
    return render(request, "portal/home.html", {"activo": "home"})


def empresa(request):
    ctx = {
        "activo": "empresa",
        "horarios": "Lunes a Viernes: 08:30 a 18:30 | Sábados: 09:00 a 14:00",
        "servicios": ["Venta de hardware y computadoras", "Redes empresariales", "Seguridad de bases de datos"],
    }
    return render(request, "portal/empresa.html", ctx)


def productos(request):
    return render(request, "portal/productos.html", {"activo": "productos", "productos": PRODUCTOS})


def oferta(request):
    ctx = {
        "activo": "oferta",
        "producto": "Workstation NovaBook Pro 16",
        "descuento": "20%",
        "precio_normal": 1850.00,
        "precio_oferta": 1480.00,
        "cualidades": "Procesador Core i9, 32 GB RAM DDR5, SSD 1 TB NVMe y garantía de 3 años.",
    }
    return render(request, "portal/oferta.html", ctx)


def localizacion(request):
    ctx = {
        "activo": "localizacion",
        "direccion": "Av. Amazonas N36-152 y Naciones Unidas, Edificio NovaTech, Quito - Ecuador",
        "coordenadas": "Latitud: -0.1762, Longitud: -78.4847",
    }
    return render(request, "portal/localizacion.html", ctx)


def noticias(request):
    return render(request, "portal/noticias.html", {"activo": "noticias", "noticias": NOTICIAS})


def contacto(request):
    """Paso 1: guarda en la tabla Contacto y envía el acuse de recibo por correo."""
    if request.method == "POST":
        form = ContactoForm(request.POST)
        if form.is_valid():
            c = form.save()  # guarda en la base de datos (tabla Contacto)
            correo_enviado = True
            try:
                send_mail(
                    subject="Acuse de recibo - NovaTech Solutions",
                    message=(
                        f"Hola {c.nombre},\n\n"
                        "Hemos recibido tu mensaje correctamente. Nuestro equipo te responderá pronto.\n\n"
                        f"Tu mensaje:\n{c.mensaje}\n\n"
                        "Atentamente,\nNovaTech Solutions S.A."
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[c.email],
                    fail_silently=False,
                )
            except Exception:
                correo_enviado = False
            return render(request, "portal/contacto_ok.html",
                          {"activo": "contacto", "contacto": c, "correo_enviado": correo_enviado})
    else:
        form = ContactoForm()
    return render(request, "portal/contacto.html", {"activo": "contacto", "form": form})


def clima(request):
    """Paso 2: página con el botón de clima."""
    return render(request, "portal/clima.html", {"activo": "clima"})


def clima_api(request):
    """Consulta OpenWeatherMap y devuelve JSON (la API key nunca llega al navegador)."""
    ciudad = request.GET.get("ciudad", "Quito").strip() or "Quito"
    if not settings.OPENWEATHER_API_KEY:
        return JsonResponse({"error": "Falta configurar la variable OPENWEATHER_API_KEY."}, status=500)
    try:
        r = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": ciudad, "appid": settings.OPENWEATHER_API_KEY, "units": "metric", "lang": "es"},
            timeout=10,
        )
    except requests.exceptions.RequestException:
        return JsonResponse({"error": "No se pudo conectar con el servicio del clima."}, status=502)

    if r.status_code == 200:
        d = r.json()
        return JsonResponse({
            "ciudad": d["name"],
            "temperatura": d["main"]["temp"],
            "humedad": d["main"]["humidity"],
            "descripcion": d["weather"][0]["description"].capitalize(),
            "viento": d["wind"]["speed"],
            "icono": d["weather"][0]["icon"],
        })
    if r.status_code == 404:
        return JsonResponse({"error": f"Ciudad '{ciudad}' no encontrada."}, status=404)
    if r.status_code == 401:
        return JsonResponse({"error": "API key inválida o aún no activada."}, status=401)
    return JsonResponse({"error": f"Error del servicio ({r.status_code})."}, status=502)
