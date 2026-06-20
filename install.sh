#!/bin/bash
# Inosuke Store installer
# Run with: sudo bash install.sh

set -e

echo "==> Checking dependencies..."
apt-get update -qq
apt-get install -y python3-gi gir1.2-gtk-3.0 policykit-1 >/dev/null 2>&1 || {
    echo "Could not auto-install dependencies. Please run:"
    echo "  sudo apt install python3-gi gir1.2-gtk-3.0 policykit-1"
}

INSTALL_DIR="/opt/inosuke-store"
echo "==> Installing to $INSTALL_DIR ..."
mkdir -p "$INSTALL_DIR"
cp -f inosuke_store.py "$INSTALL_DIR/"
cp -f apps_db.py "$INSTALL_DIR/"

echo "==> Adding menu entry..."
cp -f inosuke-store.desktop /usr/share/applications/inosuke-store.desktop

echo "==> Done!"
echo "Find 'Inosuke Store' in your applications menu, or run:"
echo "  python3 $INSTALL_DIR/inosuke_store.py"
