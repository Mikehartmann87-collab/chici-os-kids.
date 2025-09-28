#!/bin/bash
set -e

echo "📦 Installiere Chici OS Kids Module..."

mkdir -p ~/chici_os_kids/protokolle/wochenberichte
mkdir -p ~/chici_os_kids/static

touch ~/chici_os_kids/kids_chat.log
touch ~/chici_os_kids/kids_usage.log

echo "✅ Installation abgeschlossen."
echo "👉 Jetzt bitte 'python3 setup_email_config.py' starten, um E-Mail-Setup durchzuführen."
