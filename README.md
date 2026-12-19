# EYE TOOL para Termux

EYE TOOL es un kit multipropósito de utilidades locales con estética de terminal, animación ASCII de un ojo y prompt personalizado `(eye@eye)`.

## Archivos

- `eye_tool.py`: programa principal.
- `install.sh`: instalador para Termux.
- `README.md`: estas instrucciones.

## Instalación

1. Coloca los tres archivos en la misma carpeta de Termux.
2. Abre Termux y entra en esa carpeta. Por ejemplo:

   ```bash
   cd ~/storage/downloads/eye-tool
   ```

   La ruta depende de dónde hayas guardado los archivos. Para acceder a Descargas por primera vez puedes ejecutar `termux-setup-storage`.

3. Ejecuta:

   ```bash
   bash install.sh
   ```

4. Inicia la herramienta con:

   ```bash
   eye
   ```

No necesita librerías externas. Utiliza Python 3 y módulos incluidos en Python.

## Funciones incluidas

1. Dashboard del dispositivo.
2. Diagnóstico básico de DNS y conectividad.
3. Búsqueda local de archivos.
4. Hash SHA-256.
5. Copias de seguridad ZIP.
6. Codificación y decodificación Base64 y URL.
7. Generador de contraseñas.
8. Bloc de notas local.
9. Consulta de procesos.
10. Información de almacenamiento.
11. Información y permisos de archivos.
12. Búsqueda/listado de paquetes de Termux.
13. Calculadora con evaluación limitada.
14. Formateador y validador JSON.
15. UUID y utilidades de texto.
16. Fecha, hora y temporizador.
17. Información del programa.

## Datos

- Notas: `~/.eye_tool/notes.txt`
- Copias ZIP: `~/EYE_BACKUPS/`

La opción de desinstalación elimina el programa y su lanzador, pero conserva tus notas y copias de seguridad.

## Seguridad

Las funciones de red son diagnósticos básicos; no realizan escaneos de terceros. La herramienta no incluye spam, robo de datos, acceso no autorizado ni acciones destructivas. Usa las utilidades solo en dispositivos, archivos y servicios propios o con autorización.
