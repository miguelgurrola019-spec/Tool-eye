#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EYE TOOL v1.0
Kit de utilidades locales para Termux. Solo usa la biblioteca estándar de Python.
"""

from __future__ import annotations

import ast
import base64
import datetime as dt
import hashlib
import json
import os
import platform
import re
import secrets
import shutil
import socket
import string
import subprocess
import sys
import time
import urllib.parse
import uuid
import zipfile
from pathlib import Path
from typing import Any

VERSION = "1.0"
HOME = Path.home()
APP_DIR = HOME / ".local" / "share" / "eye-tool"
DATA_DIR = HOME / ".eye_tool"
NOTES_FILE = DATA_DIR / "notes.txt"
BACKUP_DIR = HOME / "EYE_BACKUPS"

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
RED = "\033[91m"
DARK_RED = "\033[31m"
GREEN = "\033[92m"
LIME = "\033[93m"
CYAN = "\033[96m"
WHITE = "\033[97m"
GRAY = "\033[90m"


def paint(text: str, shade: str) -> str:
    return f"{shade}{text}{RESET}"


def clear() -> None:
    os.system("clear" if os.name != "nt" else "cls")


def ask(message: str) -> str:
    """Entrada con el prompt personalizado EYE."""
    cwd = Path.cwd()
    try:
        shown = "~" + str(cwd.relative_to(HOME))
        if shown == "~.":
            shown = "~"
    except ValueError:
        shown = str(cwd)
    return input(
        f"{paint('(eye@eye)', RED + BOLD)}-"
        f"{paint(f'[{shown}]', CYAN)} "
        f"{paint('>>>', GREEN)} {message}"
    ).strip()


def heading(text: str) -> None:
    print("\n" + paint("═" * 62, DARK_RED))
    print(paint(f"  {text}", WHITE + BOLD))
    print(paint("═" * 62, DARK_RED))


def pause() -> None:
    input(paint("\nPresiona Enter para volver al menú...", GRAY))


def animate_eye() -> None:
    """Dibuja el ojo carácter por carácter durante la pantalla de carga."""
    lines = [
        "             .-=======================-.",
        "         .-'       .-----------.         '-.",
        "       .'         /   E Y E     \\           '.",
        "      /          |   .-------.   |            \\",
        "     |           |  /         \\  |             |",
        "     |           | |    .-.    | |             |",
        "     |           | |   ( o )   | |             |",
        "     |           | |    '-'    | |             |",
        "     |           |  \\         /  |             |",
        "      \\           \\  '-------'  /             /",
        "       '.          '-----------'           .'",
        "         '-.___________________________.-'",
    ]
    print()
    for line in lines:
        for char in line:
            sys.stdout.write(paint(char, GREEN + BOLD) if char != " " else " ")
            sys.stdout.flush()
            time.sleep(0.0015)
        print()
    print()


def loading_screen() -> None:
    clear()
    print(paint("╔" + "═" * 58 + "╗", RED + BOLD))
    print(
        paint("║", RED + BOLD)
        + paint("                 Welcome an EYE TOOL                  ", WHITE + BOLD)
        + paint("║", RED + BOLD)
    )
    print(paint("╚" + "═" * 58 + "╝", RED + BOLD))
    print(paint("\n              Inicializando módulos EYE", GREEN + BOLD))
    for _ in range(3):
        time.sleep(0.22)
        print(paint("  •", LIME), end="", flush=True)
    print("\n")
    animate_eye()
    print(paint("                         EYE TOOL", GREEN + BOLD) + paint(f"  v{VERSION}", RED + BOLD))
    print(paint("                  LOCAL • ÚTIL • LIGERO", GRAY))
    time.sleep(0.35)


def draw_menu() -> None:
    clear()
    print(paint("╔" + "═" * 62 + "╗", RED + BOLD))
    print(
        paint("║", RED + BOLD)
        + paint("                       EYE TOOL                         ", WHITE + BOLD)
        + paint("║", RED + BOLD)
    )
    print(paint("╚" + "═" * 62 + "╝", RED + BOLD))
    # Ojo decorativo superior
    logo = [
        "                 .-=================-.",
        "            .---'       E Y E         '---.",
        "          .'       .------------- .       '.",
        "         /        /      _____      \\        \\",
        "        |        |      /     \\      |        |",
        "        |        |     |  (o)  |     |        |",
        "         \\        \\      \\___/      /        /",
        "          '.       '-------------'        .'",
        "            '---.___________________.---'",
    ]
    for line in logo:
        print(paint(line, GREEN + BOLD))
    print()
    entries = [
        ("1", "Dashboard e datos del dispositivo"),
        ("2", "Diagnóstico básico de internet y DNS"),
        ("3", "Buscar archivos por nombre"),
        ("4", "Calcular hash SHA-256"),
        ("5", "Crear copia de seguridad ZIP"),
        ("6", "Herramientas Base64 y URL"),
        ("7", "Generador de contraseñas"),
        ("8", "Bloc de notas local"),
        ("9", "Consultar procesos activos"),
        ("10", "Espacio de almacenamiento"),
        ("11", "Información y permisos de archivos"),
        ("12", "Buscar paquetes de Termux"),
        ("13", "Calculadora segura"),
        ("14", "Formateador y validador JSON"),
        ("15", "UUID y utilidades de texto"),
        ("16", "Fecha, hora y temporizador"),
        ("17", "Acerca de EYE TOOL"),
        ("0", "Salir"),
    ]
    for number, description in entries:
        print(f"  {paint(f'[{number:>2}]', RED + BOLD)} {paint(description, LIME)}")
    print()
    # Segundo detalle visual bajo las opciones
    print(paint("             <=========  ( EYE )  =========>", GREEN + BOLD))
    print(paint("─" * 64, DARK_RED))
    print(paint("           Prompt activo: (eye@eye)-[~] >>>", GRAY))


def dashboard() -> None:
    heading("DASHBOARD")
    print(f"Sistema       : {platform.system()} {platform.release()}")
    print(f"Arquitectura  : {platform.machine()}")
    print(f"Python        : {platform.python_version()}")
    print(f"Directorio    : {HOME}")
    print(f"Terminal      : {os.environ.get('TERM', 'No detectada')}")
    try:
        usage = shutil.disk_usage(HOME)
        print(
            f"Almacenamiento: {usage.free / (1024**3):.2f} GB libres "
            f"de {usage.total / (1024**3):.2f} GB"
        )
    except OSError as exc:
        print(f"Almacenamiento: no disponible ({exc})")
    uptime = Path("/proc/uptime")
    if uptime.exists():
        try:
            seconds = float(uptime.read_text().split()[0])
            print(f"Tiempo activo : {int(seconds // 3600)} h {int((seconds % 3600) // 60)} min")
        except (OSError, ValueError, IndexError):
            pass
    battery_cmd = shutil.which("termux-battery-status")
    if battery_cmd:
        try:
            result = subprocess.run([battery_cmd], capture_output=True, text=True, timeout=4, check=False)
            if result.returncode == 0:
                battery = json.loads(result.stdout)
                print(f"Batería       : {battery.get('percentage', 'N/D')}% ({battery.get('status', 'N/D')})")
        except (subprocess.SubprocessError, json.JSONDecodeError, OSError):
            pass


def network_diagnostics() -> None:
    heading("DIAGNÓSTICO DE RED")
    print("Consulta DNS y una conexión TCP de referencia. No escanea redes ni dispositivos.")
    domain = ask("Dominio para consultar [example.com]: ") or "example.com"
    domain = domain.rstrip(".")
    if not re.fullmatch(r"[A-Za-z0-9.-]{1,253}", domain) or ".." in domain:
        print(paint("Dominio no válido.", RED))
        return
    try:
        records = socket.getaddrinfo(domain, None, proto=socket.IPPROTO_TCP)
        addresses = sorted({entry[4][0] for entry in records})
        print(paint(f"\nDNS de {domain}:", GREEN))
        for address in addresses[:12]:
            print(f"  {address}")
    except socket.gaierror as exc:
        print(paint(f"No se pudo resolver el dominio: {exc}", RED))
    try:
        with socket.create_connection(("1.1.1.1", 443), timeout=3):
            print(paint("Conexión TCP a internet: disponible", GREEN))
    except OSError:
        print(paint("Conexión TCP a internet: no confirmada", LIME))


def find_files() -> None:
    heading("BUSCADOR DE ARCHIVOS")
    root = Path(ask(f"Carpeta donde buscar [{HOME}]: ") or str(HOME)).expanduser()
    needle = ask("Nombre o parte del nombre: ").lower()
    if not root.is_dir():
        print(paint("La carpeta no existe o no es válida.", RED))
        return
    if not needle:
        print(paint("Escribe un nombre para buscar.", LIME))
        return
    results: list[Path] = []
    checked = 0
    for current, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [name for name in dirs if not name.startswith(".")]
        for name in files:
            checked += 1
            if needle in name.lower():
                results.append(Path(current) / name)
                if len(results) >= 100:
                    break
        if len(results) >= 100 or checked >= 50000:
            break
    if results:
        print(paint(f"\nCoincidencias: {len(results)}", GREEN))
        for item in results:
            print(f"  {item}")
    else:
        print(paint("No se encontraron coincidencias.", LIME))
    if checked >= 50000:
        print(paint("Búsqueda detenida al alcanzar el límite de 50 000 archivos.", GRAY))


def sha256_file() -> None:
    heading("HASH SHA-256")
    path = Path(ask("Ruta del archivo: ")).expanduser()
    if not path.is_file():
        print(paint("No se encontró un archivo válido.", RED))
        return
    digest = hashlib.sha256()
    try:
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        print(f"\nArchivo : {path}")
        print(f"SHA-256 : {paint(digest.hexdigest(), GREEN + BOLD)}")
    except OSError as exc:
        print(paint(f"No se pudo leer el archivo: {exc}", RED))


def make_backup() -> None:
    heading("COPIA DE SEGURIDAD ZIP")
    source = Path(ask("Ruta del archivo o carpeta: ")).expanduser()
    if not source.exists() or source.is_symlink():
        print(paint("Ruta inexistente o no admitida.", RED))
        return
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    archive = BACKUP_DIR / f"{source.name or 'backup'}_{stamp}.zip"
    try:
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            if source.is_file():
                zf.write(source, arcname=source.name)
            else:
                for current, dirs, files in os.walk(source, followlinks=False):
                    dirs[:] = [name for name in dirs if not name.startswith(".")]
                    for name in files:
                        item = Path(current) / name
                        if item.is_symlink() or not item.is_file():
                            continue
                        zf.write(item, arcname=item.relative_to(source))
        print(paint(f"\nCopia creada: {archive}", GREEN))
    except (OSError, zipfile.BadZipFile) as exc:
        print(paint(f"No se pudo crear la copia: {exc}", RED))


def encoding_tools() -> None:
    heading("BASE64 Y URL")
    print("[1] Codificar texto en Base64")
    print("[2] Decodificar Base64")
    print("[3] Codificar texto para URL")
    print("[4] Decodificar texto de URL")
    choice = ask("Selecciona una función: ")
    value = ask("Texto: ")
    try:
        if choice == "1":
            output = base64.b64encode(value.encode("utf-8")).decode("ascii")
        elif choice == "2":
            output = base64.b64decode(value.encode("ascii"), validate=True).decode("utf-8")
        elif choice == "3":
            output = urllib.parse.quote(value, safe="")
        elif choice == "4":
            output = urllib.parse.unquote(value)
        else:
            print(paint("Opción no válida.", RED))
            return
        print(paint(f"\nResultado:\n{output}", GREEN))
    except (ValueError, UnicodeError) as exc:
        print(paint(f"No se pudo procesar el texto: {exc}", RED))


def password_generator() -> None:
    heading("GENERADOR DE CONTRASEÑAS")
    raw = ask("Longitud (8-128) [20]: ") or "20"
    try:
        length = int(raw)
    except ValueError:
        print(paint("La longitud debe ser un número.", RED))
        return
    if not 8 <= length <= 128:
        print(paint("Usa una longitud entre 8 y 128.", RED))
        return
    alphabet = string.ascii_letters + string.digits + "!@#$%&*+-_?"
    password = "".join(secrets.choice(alphabet) for _ in range(length))
    print(paint(f"\n{password}", GREEN + BOLD))
    print(paint("Guárdala en un gestor de contraseñas; no la reutilices.", GRAY))


def notes_tool() -> None:
    heading("BLOC DE NOTAS LOCAL")
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    print("[1] Añadir nota")
    print("[2] Leer notas")
    print("[3] Vaciar notas")
    choice = ask("Selecciona una función: ")
    if choice == "1":
        note = ask("Escribe tu nota: ")
        if note:
            with NOTES_FILE.open("a", encoding="utf-8") as stream:
                stream.write(f"[{dt.datetime.now().astimezone().isoformat(timespec='seconds')}] {note}\n")
            print(paint("Nota guardada.", GREEN))
    elif choice == "2":
        if NOTES_FILE.exists():
            print("\n" + NOTES_FILE.read_text(encoding="utf-8"))
        else:
            print(paint("Todavía no hay notas.", LIME))
    elif choice == "3":
        confirm = ask("Escribe BORRAR para confirmar: ")
        if confirm == "BORRAR":
            NOTES_FILE.unlink(missing_ok=True)
            print(paint("Notas eliminadas.", GREEN))
        else:
            print("Cancelado.")
    else:
        print(paint("Opción no válida.", RED))


def process_list() -> None:
    heading("PROCESOS ACTIVOS")
    ps = shutil.which("ps")
    if not ps:
        print(paint("El comando ps no está disponible.", RED))
        return
    try:
        result = subprocess.run([ps, "-A"], capture_output=True, text=True, timeout=5, check=False)
        if result.returncode == 0:
            print("\n".join(result.stdout.splitlines()[:45]))
        else:
            print(result.stderr.strip() or "No se pudo consultar la lista.")
    except subprocess.SubprocessError as exc:
        print(paint(f"Error al consultar procesos: {exc}", RED))


def storage_info() -> None:
    heading("ALMACENAMIENTO")
    path = Path(ask(f"Ruta [{HOME}]: ") or str(HOME)).expanduser()
    try:
        usage = shutil.disk_usage(path)
        gib = 1024 ** 3
        print(f"Ruta       : {path}")
        print(f"Total      : {usage.total / gib:.2f} GB")
        print(f"Usado      : {usage.used / gib:.2f} GB")
        print(f"Disponible : {usage.free / gib:.2f} GB")
        print(f"Uso        : {usage.used / usage.total * 100:.1f}%")
    except OSError as exc:
        print(paint(f"No se pudo consultar esa ruta: {exc}", RED))


def file_information() -> None:
    heading("INFORMACIÓN DE ARCHIVO")
    path = Path(ask("Ruta del archivo o carpeta: ")).expanduser()
    try:
        info = path.stat()
        print(f"Ruta       : {path}")
        print(f"Tipo       : {'Carpeta' if path.is_dir() else 'Archivo'}")
        print(f"Tamaño     : {info.st_size:,} bytes")
        print(f"Modificado : {dt.datetime.fromtimestamp(info.st_mtime).astimezone().isoformat(timespec='seconds')}")
        print(f"Permisos   : {oct(info.st_mode)[-3:]}")
        print(f"Lectura    : {'sí' if os.access(path, os.R_OK) else 'no'}")
        print(f"Escritura  : {'sí' if os.access(path, os.W_OK) else 'no'}")
        print(f"Ejecución  : {'sí' if os.access(path, os.X_OK) else 'no'}")
    except OSError as exc:
        print(paint(f"No se pudo consultar la ruta: {exc}", RED))


def termux_packages() -> None:
    heading("PAQUETES DE TERMUX")
    pkg = shutil.which("pkg")
    if not pkg:
        print(paint("No se detectó pkg. Esta opción está diseñada para Termux.", LIME))
        return
    print("[1] Buscar un paquete")
    print("[2] Mostrar paquetes instalados (primeros 60)")
    choice = ask("Selecciona una función: ")
    if choice == "1":
        term = ask("Nombre del paquete: ")
        if not term or not re.fullmatch(r"[A-Za-z0-9.+_-]{1,80}", term):
            print(paint("Nombre no válido.", RED))
            return
        command = [pkg, "search", term]
    elif choice == "2":
        command = [pkg, "list-installed"]
    else:
        print(paint("Opción no válida.", RED))
        return
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=30, check=False)
        output = result.stdout or result.stderr
        print("\n".join(output.splitlines()[:60]) or "Sin resultados.")
    except subprocess.SubprocessError as exc:
        print(paint(f"Error de pkg: {exc}", RED))


# Evaluador matemático limitado: no usa eval() y solo permite operaciones numéricas.
_ALLOWED_BINOPS = {
    ast.Add: lambda a, b: a + b,
    ast.Sub: lambda a, b: a - b,
    ast.Mult: lambda a, b: a * b,
    ast.Div: lambda a, b: a / b,
    ast.FloorDiv: lambda a, b: a // b,
    ast.Mod: lambda a, b: a % b,
    ast.Pow: lambda a, b: a ** b,
}
_ALLOWED_UNARY = {ast.UAdd: lambda a: a, ast.USub: lambda a: -a}


def safe_math(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return safe_math(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINOPS:
        left, right = safe_math(node.left), safe_math(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponente demasiado grande.")
        result = _ALLOWED_BINOPS[type(node.op)](left, right)
        if not math_is_finite(result):
            raise ValueError("El resultado no es finito.")
        return result
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARY:
        return _ALLOWED_UNARY[type(node.op)](safe_math(node.operand))
    raise ValueError("Solo se permiten números y + - * / // % ** y paréntesis.")


def math_is_finite(value: float) -> bool:
    try:
        return abs(value) != float("inf") and value == value
    except TypeError:
        return False


def calculator() -> None:
    heading("CALCULADORA")
    expression = ask("Operación (ej. (25*4)/2): ")
    try:
        tree = ast.parse(expression, mode="eval")
        result = safe_math(tree)
        print(paint(f"\nResultado: {result}", GREEN + BOLD))
    except (SyntaxError, ValueError, ZeroDivisionError, OverflowError) as exc:
        print(paint(f"Operación no válida: {exc}", RED))


def json_tool() -> None:
    heading("JSON")
    print("[1] Formatear un archivo JSON")
    print("[2] Validar un texto JSON")
    choice = ask("Selecciona una función: ")
    if choice == "1":
        path = Path(ask("Ruta del archivo JSON: ")).expanduser()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            formatted = json.dumps(data, indent=4, ensure_ascii=False)
            output_path = path.with_name(path.stem + "_formatted" + path.suffix)
            output_path.write_text(formatted + "\n", encoding="utf-8")
            print(paint(f"JSON válido. Guardado en: {output_path}", GREEN))
        except (OSError, json.JSONDecodeError) as exc:
            print(paint(f"No se pudo procesar: {exc}", RED))
    elif choice == "2":
        raw = ask("Pega el JSON en una sola línea: ")
        try:
            json.loads(raw)
            print(paint("JSON válido.", GREEN))
        except json.JSONDecodeError as exc:
            print(paint(f"JSON no válido: {exc}", RED))
    else:
        print(paint("Opción no válida.", RED))


def text_utilities() -> None:
    heading("UUID Y UTILIDADES DE TEXTO")
    print("[1] Generar UUID")
    print("[2] Contar caracteres y palabras")
    print("[3] Invertir texto")
    choice = ask("Selecciona una función: ")
    if choice == "1":
        print(paint(f"\n{uuid.uuid4()}", GREEN + BOLD))
    elif choice in {"2", "3"}:
        value = ask("Texto: ")
        if choice == "2":
            print(f"Caracteres: {len(value)}")
            print(f"Palabras  : {len(value.split())}")
            print(f"Líneas    : {len(value.splitlines()) or 1}")
        else:
            print(paint(value[::-1], GREEN))
    else:
        print(paint("Opción no válida.", RED))


def time_tools() -> None:
    heading("FECHA, HORA Y TEMPORIZADOR")
    print(f"Fecha y hora local: {dt.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %Z')}")
    raw = ask("Temporizador en segundos (Enter para omitir): ")
    if not raw:
        return
    try:
        seconds = int(raw)
        if not 1 <= seconds <= 3600:
            raise ValueError
    except ValueError:
        print(paint("Usa un número entre 1 y 3600.", RED))
        return
    while seconds:
        print(f"\rTiempo restante: {seconds:4d} s", end="", flush=True)
        time.sleep(1)
        seconds -= 1
    print("\n" + paint("Temporizador finalizado.", GREEN + BOLD))


def about() -> None:
    heading("ACERCA DE EYE TOOL")
    print("EYE TOOL es un conjunto de utilidades locales para Termux.")
    print("Versión          :", VERSION)
    print("Dependencias     : Python 3 (biblioteca estándar)")
    print("Configuración    :", DATA_DIR)
    print("Copias ZIP       :", BACKUP_DIR)
    print()
    print("No contiene funciones de spam, acceso no autorizado ni escaneo")
    print("de redes ajenas. Utiliza las herramientas únicamente en tus")
    print("archivos y dispositivos o con autorización.")


def uninstall() -> None:
    heading("DESINSTALAR EYE TOOL")
    print("Se eliminarán el programa instalado y su lanzador.")
    print("Tus notas y copias de seguridad se conservarán.")
    confirm = ask("Escribe DESINSTALAR para confirmar: ")
    if confirm != "DESINSTALAR":
        print("Cancelado.")
        return
    launcher = Path(os.environ.get("PREFIX", "/data/data/com.termux/files/usr")) / "bin" / "eye"
    installed_script = APP_DIR / "eye_tool.py"
    try:
        launcher.unlink(missing_ok=True)
        installed_script.unlink(missing_ok=True)
        try:
            APP_DIR.rmdir()
        except OSError:
            pass
        print(paint("EYE TOOL desinstalado. Las notas y copias siguen guardadas.", GREEN))
        print("Cierra esta sesión con: exit")
    except OSError as exc:
        print(paint(f"No se pudo completar la desinstalación: {exc}", RED))


def main() -> None:
    loading_screen()
    while True:
        draw_menu()
        choice = ask("Selecciona una opción: ")
        actions = {
            "1": dashboard,
            "2": network_diagnostics,
            "3": find_files,
            "4": sha256_file,
            "5": make_backup,
            "6": encoding_tools,
            "7": password_generator,
            "8": notes_tool,
            "9": process_list,
            "10": storage_info,
            "11": file_information,
            "12": termux_packages,
            "13": calculator,
            "14": json_tool,
            "15": text_utilities,
            "16": time_tools,
            "17": about,
            "18":  rm
        }
        if choice == "0":
            print(paint("\nEYE TOOL cerrado. Bye.", GREEN + BOLD))
            break
        action = actions.get(choice)
        if action is None:
            print(paint("Opción no válida.", RED))
            time.sleep(0.8)
            continue
        try:
            action()
        except KeyboardInterrupt:
            print(paint("\nOperación cancelada.", LIME))
        except Exception as exc:
            print(paint(f"\nError controlado: {exc}", RED))
        pause()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(paint("\nEYE TOOL cerrado.", GREEN))
