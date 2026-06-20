#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
INOSUKE App Store
A lightweight GTK3 software center for Lubuntu/Debian-based systems.
Uses apt/dpkg under the hood. Dark cyberpunk theme.

Run with: python3 inosuke_store.py
Requires: python3-gi, gir1.2-gtk-3.0, policykit-1 (pkexec), apt
"""

import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GdkPixbuf, GLib, Gdk, Pango

import subprocess
import threading
import shutil

from apps_db import APPS, CATEGORIES

APP_TITLE = "INOSUKE App Store"
FALLBACK_ICON_NAMES = ["package-x-generic", "application-x-executable", "applications-other"]

# ---------------------------------------------------------------------------
# Dark cyberpunk CSS theme
# ---------------------------------------------------------------------------
CSS = """
window {
    background-color: #0d0f14;
}
#sidebar {
    background-color: #11141b;
    border-right: 1px solid #1f2430;
}
#sidebar row {
    padding: 10px 14px;
    color: #b9c2d0;
}
#sidebar row:selected {
    background-color: #1a2230;
    border-left: 3px solid #00e5ff;
    color: #00e5ff;
}
#topbar {
    background-color: #11141b;
    border-bottom: 1px solid #1f2430;
    padding: 10px;
}
#searchentry {
    background-color: #1a1e27;
    color: #e6e9ef;
    border: 1px solid #2a3040;
    border-radius: 6px;
    padding: 6px 10px;
}
#apptitle {
    color: #00e5ff;
    font-weight: 800;
    font-size: 18px;
    letter-spacing: 1px;
}
#appcard {
    background-color: #161a23;
    border: 1px solid #232a38;
    border-radius: 10px;
    padding: 10px;
}
#appcard:hover {
    border: 1px solid #00e5ff;
}
#appname {
    color: #f1f3f7;
    font-weight: 700;
    font-size: 13px;
}
#appdesc {
    color: #8b94a7;
    font-size: 11px;
}
#categorytag {
    color: #5d6b8a;
    font-size: 10px;
}
.install-btn {
    background-image: none;
    background-color: #00bfa6;
    color: #00150f;
    border-radius: 6px;
    font-weight: 700;
    padding: 5px 14px;
    border: none;
}
.install-btn:hover {
    background-color: #00e5ff;
}
.uninstall-btn {
    background-image: none;
    background-color: #2a2f3a;
    color: #ff6b6b;
    border-radius: 6px;
    font-weight: 700;
    padding: 5px 14px;
    border: 1px solid #ff6b6b;
}
.uninstall-btn:hover {
    background-color: #3a2027;
}
.busy-btn {
    background-image: none;
    background-color: #3a3f4a;
    color: #aab2c0;
    border-radius: 6px;
    font-weight: 600;
    padding: 5px 14px;
    border: none;
}
#statusbar {
    background-color: #11141b;
    border-top: 1px solid #1f2430;
    color: #6e7a90;
    padding: 6px 12px;
    font-size: 11px;
}
scrolledwindow, viewport {
    background-color: #0d0f14;
}
"""


# ---------------------------------------------------------------------------
# Helpers: dpkg / apt status checks
# ---------------------------------------------------------------------------
def is_installed(package_name: str) -> bool:
    """Check via dpkg whether a package is installed."""
    try:
        result = subprocess.run(
            ["dpkg-query", "-W", "-f=${Status}", package_name],
            capture_output=True, text=True, timeout=5
        )
        return "install ok installed" in result.stdout
    except Exception:
        return False


def find_icon_pixbuf(icon_name: str, size: int = 48):
    """Try to load an icon from the current icon theme; fall back to generic."""
    theme = Gtk.IconTheme.get_default()
    candidates = [icon_name] + FALLBACK_ICON_NAMES
    for name in candidates:
        if theme.has_icon(name):
            try:
                return theme.load_icon(name, size, Gtk.IconLookupFlags.FORCE_SIZE)
            except Exception:
                continue
    # absolute last resort: blank pixbuf
    pixbuf = GdkPixbuf.Pixbuf.new(GdkPixbuf.Colorspace.RGB, True, 8, size, size)
    pixbuf.fill(0x232a38ff)
    return pixbuf


# ---------------------------------------------------------------------------
# Main Window
# ---------------------------------------------------------------------------
class AppCard(Gtk.Box):
    def __init__(self, app_info, on_status_change=None):
        super().__init__(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        self.app_info = app_info
        self.on_status_change = on_status_change
        self.set_name("appcard")
        self.set_margin_top(6)
        self.set_margin_bottom(6)
        self.set_margin_start(8)
        self.set_margin_end(8)

        # Icon
        pixbuf = find_icon_pixbuf(app_info["icon"], 48)
        icon_img = Gtk.Image.new_from_pixbuf(pixbuf)
        icon_img.set_margin_start(6)
        self.pack_start(icon_img, False, False, 0)

        # Text column
        text_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        text_box.set_valign(Gtk.Align.CENTER)

        name_label = Gtk.Label(label=app_info["name"], xalign=0)
        name_label.set_name("appname")
        text_box.pack_start(name_label, False, False, 0)

        desc_label = Gtk.Label(label=app_info["desc"], xalign=0)
        desc_label.set_name("appdesc")
        desc_label.set_line_wrap(True)
        desc_label.set_max_width_chars(50)
        desc_label.set_ellipsize(Pango.EllipsizeMode.END)
        text_box.pack_start(desc_label, False, False, 0)

        cat_label = Gtk.Label(label=app_info["category"], xalign=0)
        cat_label.set_name("categorytag")
        text_box.pack_start(cat_label, False, False, 0)

        self.pack_start(text_box, True, True, 0)

        # Button column
        self.action_btn = Gtk.Button()
        self.action_btn.set_valign(Gtk.Align.CENTER)
        self.action_btn.set_margin_end(10)
        self.action_btn.connect("clicked", self.on_click)
        self.pack_start(self.action_btn, False, False, 0)

        self.refresh_status()

    def refresh_status(self):
        installed = is_installed(self.app_info["package"])
        self.installed = installed
        ctx = self.action_btn.get_style_context()
        ctx.remove_class("install-btn")
        ctx.remove_class("uninstall-btn")
        ctx.remove_class("busy-btn")
        if installed:
            self.action_btn.set_label("Uninstall")
            ctx.add_class("uninstall-btn")
        else:
            self.action_btn.set_label("Install")
            ctx.add_class("install-btn")
        self.action_btn.set_sensitive(True)

    def set_busy(self, text):
        self.action_btn.set_sensitive(False)
        ctx = self.action_btn.get_style_context()
        ctx.remove_class("install-btn")
        ctx.remove_class("uninstall-btn")
        ctx.add_class("busy-btn")
        self.action_btn.set_label(text)

    def on_click(self, _btn):
        pkg = self.app_info["package"]
        if self.installed:
            self.set_busy("Removing...")
            threading.Thread(target=self.run_action, args=(["pkexec", "apt-get", "remove", "-y", pkg],), daemon=True).start()
        else:
            self.set_busy("Installing...")
            threading.Thread(target=self.run_action, args=(["pkexec", "apt-get", "install", "-y", pkg],), daemon=True).start()

    def run_action(self, cmd):
        try:
            subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        except Exception:
            pass
        GLib.idle_add(self.refresh_status)
        if self.on_status_change:
            GLib.idle_add(self.on_status_change)


class InosukeStore(Gtk.Window):
    def __init__(self):
        super().__init__(title=APP_TITLE)
        self.set_default_size(980, 640)
        self.set_position(Gtk.WindowPosition.CENTER)

        self.current_category = "All"
        self.search_text = ""
        self.cards = []

        self.build_ui()
        self.apply_css()
        self.populate_apps()

    # ---------------- UI construction ----------------
    def build_ui(self):
        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.add(root)

        # Top bar
        topbar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        topbar.set_name("topbar")
        title_label = Gtk.Label(label="INOSUKE STORE")
        title_label.set_name("apptitle")
        topbar.pack_start(title_label, False, False, 10)

        self.search_entry = Gtk.SearchEntry()
        self.search_entry.set_name("searchentry")
        self.search_entry.set_placeholder_text("Search apps...")
        self.search_entry.connect("search-changed", self.on_search_changed)
        self.search_entry.set_hexpand(True)
        topbar.pack_start(self.search_entry, True, True, 10)

        root.pack_start(topbar, False, False, 0)

        # Body: sidebar + content
        body = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        root.pack_start(body, True, True, 0)

        # Sidebar
        sidebar_scroll = Gtk.ScrolledWindow()
        sidebar_scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        sidebar_scroll.set_size_request(190, -1)

        self.sidebar_list = Gtk.ListBox()
        self.sidebar_list.set_name("sidebar")
        self.sidebar_list.connect("row-selected", self.on_category_selected)

        all_row = Gtk.ListBoxRow()
        all_label = Gtk.Label(label="All Apps", xalign=0)
        all_row.add(all_label)
        all_row.category = "All"
        self.sidebar_list.add(all_row)

        for cat in CATEGORIES:
            row = Gtk.ListBoxRow()
            label = Gtk.Label(label=cat, xalign=0)
            row.add(label)
            row.category = cat
            self.sidebar_list.add(row)

        sidebar_scroll.add(self.sidebar_list)
        body.pack_start(sidebar_scroll, False, False, 0)

        # Content area
        self.content_scroll = Gtk.ScrolledWindow()
        self.content_scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)

        self.app_list_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        self.app_list_box.set_margin_top(10)
        self.app_list_box.set_margin_bottom(10)
        self.app_list_box.set_margin_start(10)
        self.app_list_box.set_margin_end(10)

        self.content_scroll.add(self.app_list_box)
        body.pack_start(self.content_scroll, True, True, 0)

        # Status bar
        self.status_label = Gtk.Label(label="Ready.", xalign=0)
        self.status_label.set_name("statusbar")
        root.pack_start(self.status_label, False, False, 0)

        self.sidebar_list.select_row(all_row)

    def apply_css(self):
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode("utf-8"))
        screen = Gdk.Screen.get_default()
        Gtk.StyleContext.add_provider_for_screen(
            screen, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

    # ---------------- App list population ----------------
    def populate_apps(self):
        for child in self.app_list_box.get_children():
            self.app_list_box.remove(child)
        self.cards = []

        filtered = APPS
        if self.current_category != "All":
            filtered = [a for a in filtered if a["category"] == self.current_category]
        if self.search_text:
            q = self.search_text.lower()
            filtered = [a for a in filtered if q in a["name"].lower() or q in a["desc"].lower()]

        if not filtered:
            empty_label = Gtk.Label(label="No apps found.")
            empty_label.set_name("appdesc")
            self.app_list_box.pack_start(empty_label, False, False, 20)
        else:
            for app_info in filtered:
                card = AppCard(app_info, on_status_change=self.update_status_count)
                self.app_list_box.pack_start(card, False, False, 0)
                self.cards.append(card)

        self.app_list_box.show_all()
        self.update_status_count()

    def update_status_count(self):
        installed_count = sum(1 for c in self.cards if is_installed(c.app_info["package"]))
        total = len(self.cards)
        self.status_label.set_text(f"Showing {total} apps  |  {installed_count} installed  |  Category: {self.current_category}")

    # ---------------- Event handlers ----------------
    def on_category_selected(self, _listbox, row):
        if row is None:
            return
        self.current_category = row.category
        self.populate_apps()

    def on_search_changed(self, entry):
        self.search_text = entry.get_text().strip()
        self.populate_apps()


def check_dependencies():
    missing = []
    if shutil.which("pkexec") is None:
        missing.append("policykit-1 (pkexec)")
    if shutil.which("apt-get") is None:
        missing.append("apt-get")
    return missing


def main():
    missing = check_dependencies()
    if missing:
        print("Warning: missing dependencies:", ", ".join(missing))
        print("Install/uninstall actions may fail without them.")

    win = InosukeStore()
    win.connect("destroy", Gtk.main_quit)
    win.show_all()
    Gtk.main()


if __name__ == "__main__":
    main()
