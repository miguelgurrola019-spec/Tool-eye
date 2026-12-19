#!/data/data/com.termux/files/usr/bin/bash
# Instalador de EYE TOOL para Termux.
set -eu

if [ -z "${PREFIX:-}" ] || [ ! -d "$PREFIX/bin" ]; then
    echo "[!] Este instalador está diseñado para Termux."
    echo "    Abre Termux y ejecuta: bash install.sh"
    exit 1
fi

SOURCE_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
SOURCE_FILE="$SOURCE_DIR/eye_tool.py"
APP_DIR="$HOME/.local/share/eye-tool"
BIN_DIR="$PREFIX/bin"

if [ ! -f "$SOURCE_FILE" ]; then
    echo "[!] No se encontró eye_tool.py junto a install.sh."
    exit 1
fi

if ! command -v python >/dev/null 2>&1; then
    echo "[*] Instalando Python..."
    pkg install -y python
fi

mkdir -p "$APP_DIR"
cp "$SOURCE_FILE" "$APP_DIR/eye_tool.py"
chmod 700 "$APP_DIR/eye_tool.py"

cat > "$BIN_DIR/eye" <<'LAUNCHER'
#!/data/data/com.termux/files/usr/bin/sh
exec python "$HOME/.local/share/eye-tool/eye_tool.py" "$@"
LAUNCHER
chmod 700 "$BIN_DIR/eye"

echo
echo "=============================================="
echo "          EYE TOOL instalado"
echo "=============================================="
echo "Ejecuta: eye"
echo "Para desinstalar: abre EYE TOOL y elige [17] (si se muestra)"
echo "o elimina manualmente: rm -f \"$BIN_DIR/eye\""
echo
