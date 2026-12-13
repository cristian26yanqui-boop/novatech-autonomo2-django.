import requests
from django.conf import settings
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import render

from .forms import ContactoForm
from .models import Noticia, OfertaMes, Producto


def home(request):
    ctx = {
        "activo": "home",
        "total_productos": Producto.objects.count(),
        "total_ofertas": OfertaMes.objects.filter(activo=True).count(),
        "total_noticias": Noticia.objects.count(),
    }
    return render(request, "portal/home.html", ctx)


def empresa(request):
    ctx = {
        "activo": "empresa",
        "mision": (
            "Proveer soluciones integrales de equipamiento tecnológico, redes empresariales, "
            "middleware y seguridad de bases de datos que impulsen la transformación digital "
            "segura de las organizaciones en el Ecuador."
        ),
        "vision": (
            "Consolidarnos al 2030 como el referente nacional en infraestructura tecnológica "
            "y protección de datos corporativos, reconocidos por la excelencia técnica, "
            "innovación continua y cercanía con nuestros clientes."
        ),
        "valores": [
            ("Seguridad e Integridad", "Protegemos la confidencialidad y disponibilidad de la información."),
            ("Innovación Continua", "Adoptamos arquitecturas modernas, APIs REST y estándares abiertos."),
            ("Compromiso con el Cliente", "Acompañamiento técnico oportuno antes, durante y después de cada proyecto."),
            ("Transparencia y Ética", "Relaciones comerciales claras, garantía real y cumplimiento normativo."),
        ],
        "horarios": "Lunes a Viernes: 08:30 a 18:30 | Sábados: 09:00 a 14:00",
        "colaboradores": [
            {
                "nombre": "Ing. Cristian Yanqui",
                "cargo": "Gerente General",
                "area": "Dirección Estratégica y Arquitectura",
                "foto": "portal/colab_gerente.png",
            },
            {
                "nombre": "Ing. Andrea Morales",
                "cargo": "Directora de Tecnología",
                "area": "Infraestructura, Redes y Servidores",
                "foto": "portal/colab_ti.png",
            },
            {
                "nombre": "Ing. Luis Ramírez",
                "cargo": "Líder de Seguridad y BD",
                "area": "Auditoría, Middleware y Respaldos",
                "foto": "portal/colab_seguridad.png",
            },
            {
                "nombre": "Lic. Valeria Paredes",
                "cargo": "Directora Comercial",
                "area": "Ventas Corporativas y Atención al Cliente",
                "foto": "portal/colab_comercial.png",
            },
        ],
    }
    return render(request, "portal/empresa.html", ctx)


def productos(request):
    """Carga los productos directamente desde la base de datos."""
    lista = Producto.objects.all()
    return render(request, "portal/productos.html", {"activo": "productos", "productos": lista})


def oferta(request):
    """Carga las ofertas del mes vigentes directamente desde la base de datos."""
    ofertas = OfertaMes.objects.filter(activo=True).select_related("producto")
    return render(request, "portal/oferta.html", {"activo": "oferta", "ofertas": ofertas})


def localizacion(request):
    ctx = {
        "activo": "localizacion",
        "direccion": "Av. Amazonas N36-152 y Naciones Unidas, Edificio NovaTech, Quito - Ecuador",
        "coordenadas": "Latitud: -0.1762, Longitud: -78.4847",
        "telefono": "(02) 394-8200",
        "horarios": "Lunes a Viernes: 08:30 a 18:30 | Sábados: 09:00 a 14:00",
    }
    return render(request, "portal/localizacion.html", ctx)


def noticias(request):
    """Carga las noticias desde la tabla Noticia de la base de datos."""
    lista = Noticia.objects.all()
    return render(request, "portal/noticias.html", {"activo": "noticias", "noticias": lista})


def contacto(request):
    """Guarda en la tabla Contacto y envía el acuse de recibo por correo."""
    if request.method == "POST":
        form = ContactoForm(request.POST)
        if form.is_valid():
            c = form.save()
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
            return render(
                request,
                "portal/contacto_ok.html",
                {"activo": "contacto", "contacto": c, "correo_enviado": correo_enviado},
            )
    else:
        form = ContactoForm()
    return render(request, "portal/contacto.html", {"activo": "contacto", "form": form})


def clima(request):
    """Página con el reporteador de clima."""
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
