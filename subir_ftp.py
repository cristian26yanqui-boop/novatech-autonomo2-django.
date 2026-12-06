"""Sube el proyecto por FTP usando ftplib (Paso 1, punto 5).

Uso (PowerShell):
    $env:FTP_HOST="ftp.tuservidor.com"; $env:FTP_USER="usuario"; $env:FTP_PASS="clave"
    python subir_ftp.py
Opcional: FTP_DIR (carpeta remota, por defecto /novatech)
"""
import os
from ftplib import FTP, error_perm

HOST = os.environ["FTP_HOST"]
USER = os.environ["FTP_USER"]
PASSWORD = os.environ["FTP_PASS"]
REMOTE_DIR = os.environ.get("FTP_DIR", "/novatech")
EXCLUIR = {"venv", "__pycache__", ".git", "db.sqlite3", ".idea", ".vscode"}


def crear_dir(ftp, ruta):
    try:
        ftp.mkd(ruta)
    except error_perm:
        pass  # ya existe


def subir_carpeta(ftp, local, remoto):
    crear_dir(ftp, remoto)
    for nombre in sorted(os.listdir(local)):
        if nombre in EXCLUIR:
            continue
        ruta_local = os.path.join(local, nombre)
        ruta_remota = f"{remoto}/{nombre}"
        if os.path.isdir(ruta_local):
            subir_carpeta(ftp, ruta_local, ruta_remota)
        else:
            with open(ruta_local, "rb") as f:
                ftp.storbinary(f"STOR {ruta_remota}", f)
            print("Subido:", ruta_remota)


def main():
    with FTP(HOST, timeout=30) as ftp:
        ftp.login(USER, PASSWORD)
        print("Conectado a", HOST)
        subir_carpeta(ftp, os.path.dirname(os.path.abspath(__file__)), REMOTE_DIR)
    print("Proyecto subido correctamente por FTP.")


if __name__ == "__main__":
    main()
