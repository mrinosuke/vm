# -*- coding: utf-8 -*-
"""
Inosuke App Store - App Database
Each app: package (apt package name), name (display), desc (short description),
icon (icon name to look up in system theme), category
"""

APPS = [
    # ---------------- Browsers ----------------
    {"package": "firefox", "name": "Firefox", "desc": "Fast, private, open-source web browser.", "icon": "firefox", "category": "Browser"},
    {"package": "chromium-browser", "name": "Chromium", "desc": "Open-source browser, base of Google Chrome.", "icon": "chromium", "category": "Browser"},
    {"package": "epiphany-browser", "name": "GNOME Web", "desc": "Lightweight, simple web browser.", "icon": "web-browser", "category": "Browser"},
    {"package": "qutebrowser", "name": "qutebrowser", "desc": "Keyboard-driven, minimal browser.", "icon": "qutebrowser", "category": "Browser"},
    {"package": "falkon", "name": "Falkon", "desc": "Lightweight Qt-based web browser.", "icon": "falkon", "category": "Browser"},

    # ---------------- Office ----------------
    {"package": "libreoffice", "name": "LibreOffice Suite", "desc": "Full office suite: Writer, Calc, Impress.", "icon": "libreoffice-startcenter", "category": "Office"},
    {"package": "libreoffice-writer", "name": "LibreOffice Writer", "desc": "Word processor, like MS Word.", "icon": "libreoffice-writer", "category": "Office"},
    {"package": "libreoffice-calc", "name": "LibreOffice Calc", "desc": "Spreadsheet app, like MS Excel.", "icon": "libreoffice-calc", "category": "Office"},
    {"package": "libreoffice-impress", "name": "LibreOffice Impress", "desc": "Presentation app, like MS PowerPoint.", "icon": "libreoffice-impress", "category": "Office"},
    {"package": "abiword", "name": "AbiWord", "desc": "Lightweight word processor.", "icon": "abiword", "category": "Office"},
    {"package": "gnumeric", "name": "Gnumeric", "desc": "Lightweight spreadsheet application.", "icon": "gnumeric", "category": "Office"},
    {"package": "xpdf", "name": "Xpdf", "desc": "Simple, fast PDF viewer.", "icon": "xpdf", "category": "Office"},
    {"package": "evince", "name": "Document Viewer", "desc": "View PDFs and documents.", "icon": "evince", "category": "Office"},
    {"package": "focuswriter", "name": "FocusWriter", "desc": "Distraction-free writing tool.", "icon": "focuswriter", "category": "Office"},
    {"package": "scribus", "name": "Scribus", "desc": "Desktop publishing & page layout.", "icon": "scribus", "category": "Office"},

    # ---------------- Media / Video / Music ----------------
    {"package": "vlc", "name": "VLC Media Player", "desc": "Plays almost any video/audio format.", "icon": "vlc", "category": "Media"},
    {"package": "mpv", "name": "mpv", "desc": "Minimal, powerful video player.", "icon": "mpv", "category": "Media"},
    {"package": "smplayer", "name": "SMPlayer", "desc": "Feature-rich media player front-end.", "icon": "smplayer", "category": "Media"},
    {"package": "audacious", "name": "Audacious", "desc": "Lightweight music player.", "icon": "audacious", "category": "Media"},
    {"package": "rhythmbox", "name": "Rhythmbox", "desc": "Music player & library organizer.", "icon": "rhythmbox", "category": "Media"},
    {"package": "clementine", "name": "Clementine", "desc": "Modern music player & library manager.", "icon": "clementine", "category": "Media"},
    {"package": "audacity", "name": "Audacity", "desc": "Record and edit audio tracks.", "icon": "audacity", "category": "Media"},
    {"package": "kodi", "name": "Kodi", "desc": "Home theatre / media center software.", "icon": "kodi", "category": "Media"},
    {"package": "handbrake", "name": "HandBrake", "desc": "Convert video to different formats.", "icon": "fr.handbrake.ghb", "category": "Media"},
    {"package": "obs-studio", "name": "OBS Studio", "desc": "Screen recording & live streaming.", "icon": "obs", "category": "Media"},
    {"package": "shotcut", "name": "Shotcut", "desc": "Free, open-source video editor.", "icon": "shotcut", "category": "Media"},
    {"package": "kdenlive", "name": "Kdenlive", "desc": "Powerful non-linear video editor.", "icon": "kdenlive", "category": "Media"},

    # ---------------- Graphics / Photo ----------------
    {"package": "gimp", "name": "GIMP", "desc": "Advanced image editor, like Photoshop.", "icon": "gimp", "category": "Graphics"},
    {"package": "pinta", "name": "Pinta", "desc": "Simple image editor, like MS Paint+.", "icon": "pinta", "category": "Graphics"},
    {"package": "inkscape", "name": "Inkscape", "desc": "Vector graphics editor (logos, art).", "icon": "inkscape", "category": "Graphics"},
    {"package": "krita", "name": "Krita", "desc": "Digital painting & illustration tool.", "icon": "krita", "category": "Graphics"},
    {"package": "shotwell", "name": "Shotwell", "desc": "Photo manager & organizer.", "icon": "shotwell", "category": "Graphics"},
    {"package": "gthumb", "name": "gThumb", "desc": "Image viewer and basic editor.", "icon": "gthumb", "category": "Graphics"},
    {"package": "darktable", "name": "darktable", "desc": "Photography workflow & RAW editor.", "icon": "darktable", "category": "Graphics"},
    {"package": "blender", "name": "Blender", "desc": "3D modeling, animation, rendering.", "icon": "blender", "category": "Graphics"},

    # ---------------- Internet / Communication ----------------
    {"package": "thunderbird", "name": "Thunderbird", "desc": "Email client by Mozilla.", "icon": "thunderbird", "category": "Internet"},
    {"package": "filezilla", "name": "FileZilla", "desc": "FTP client for file transfers.", "icon": "filezilla", "category": "Internet"},
    {"package": "transmission-gtk", "name": "Transmission", "desc": "Lightweight BitTorrent client.", "icon": "transmission", "category": "Internet"},
    {"package": "qbittorrent", "name": "qBittorrent", "desc": "Feature-rich BitTorrent client.", "icon": "qbittorrent", "category": "Internet"},
    {"package": "hexchat", "name": "HexChat", "desc": "IRC chat client.", "icon": "hexchat", "category": "Internet"},
    {"package": "remmina", "name": "Remmina", "desc": "Remote desktop client (RDP/VNC).", "icon": "remmina", "category": "Internet"},

    # ---------------- System Tools ----------------
    {"package": "gparted", "name": "GParted", "desc": "Partition editor for disks.", "icon": "gparted", "category": "System Tools"},
    {"package": "htop", "name": "htop", "desc": "Interactive process/resource monitor.", "icon": "utilities-system-monitor", "category": "System Tools"},
    {"package": "synaptic", "name": "Synaptic", "desc": "Advanced package manager GUI.", "icon": "synaptic", "category": "System Tools"},
    {"package": "timeshift", "name": "Timeshift", "desc": "System backup & restore tool.", "icon": "timeshift", "category": "System Tools"},
    {"package": "bleachbit", "name": "BleachBit", "desc": "Clean junk files, free up space.", "icon": "bleachbit", "category": "System Tools"},
    {"package": "gnome-disk-utility", "name": "Disks", "desc": "Manage disks & drives.", "icon": "gnome-disks", "category": "System Tools"},
    {"package": "stacer", "name": "Stacer", "desc": "System optimizer & monitor.", "icon": "stacer", "category": "System Tools"},
    {"package": "neofetch", "name": "Neofetch", "desc": "Show system info in terminal.", "icon": "utilities-terminal", "category": "System Tools"},
    {"package": "baobab", "name": "Disk Usage Analyzer", "desc": "See what's using your disk space.", "icon": "baobab", "category": "System Tools"},
    {"package": "grsync", "name": "Grsync", "desc": "GUI for rsync file syncing/backup.", "icon": "grsync", "category": "System Tools"},

    # ---------------- Archive / File Tools ----------------
    {"package": "file-roller", "name": "Archive Manager", "desc": "Create & extract zip/rar/tar files.", "icon": "file-roller", "category": "Utilities"},
    {"package": "p7zip-full", "name": "7-Zip (p7zip)", "desc": "Support for .7z archive format.", "icon": "application-x-7z-compressed", "category": "Utilities"},
    {"package": "unrar", "name": "UnRAR", "desc": "Extract .rar archive files.", "icon": "application-x-rar", "category": "Utilities"},
    {"package": "pcmanfm-qt", "name": "PCManFM-Qt", "desc": "Lightweight file manager.", "icon": "pcmanfm-qt", "category": "Utilities"},
    {"package": "doublecmd-gtk", "name": "Double Commander", "desc": "Dual-pane file manager.", "icon": "doublecmd", "category": "Utilities"},

    # ---------------- Productivity / Notes ----------------
    {"package": "simplenote", "name": "Simplenote", "desc": "Simple cloud note-taking app.", "icon": "simplenote", "category": "Productivity"},
    {"package": "gnote", "name": "Gnote", "desc": "Lightweight note-taking app.", "icon": "gnote", "category": "Productivity"},
    {"package": "xpad", "name": "Xpad", "desc": "Sticky notes for your desktop.", "icon": "xpad", "category": "Productivity"},
    {"package": "planner", "name": "Planner", "desc": "To-do list & task manager.", "icon": "planner", "category": "Productivity"},
    {"package": "task", "name": "Taskwarrior", "desc": "Command-line task management.", "icon": "utilities-terminal", "category": "Productivity"},
    {"package": "zim", "name": "Zim", "desc": "Desktop wiki / notebook app.", "icon": "zim", "category": "Productivity"},

    # ---------------- Programming / Dev ----------------
    {"package": "code", "name": "VS Code", "desc": "Popular source code editor.", "icon": "vscode", "category": "Development"},
    {"package": "git", "name": "Git", "desc": "Version control system.", "icon": "git", "category": "Development"},
    {"package": "geany", "name": "Geany", "desc": "Lightweight IDE/text editor.", "icon": "geany", "category": "Development"},
    {"package": "sublime-text", "name": "Sublime Text", "desc": "Fast, elegant text editor.", "icon": "sublime-text", "category": "Development"},
    {"package": "python3", "name": "Python 3", "desc": "Python programming language.", "icon": "python", "category": "Development"},
    {"package": "build-essential", "name": "Build Essential", "desc": "C/C++ compiler & build tools.", "icon": "applications-development", "category": "Development"},
    {"package": "default-jdk", "name": "Java JDK", "desc": "Java development kit.", "icon": "java", "category": "Development"},
    {"package": "nodejs", "name": "Node.js", "desc": "JavaScript runtime for servers.", "icon": "nodejs", "category": "Development"},
    {"package": "arduino", "name": "Arduino IDE", "desc": "Program Arduino/ESP boards.", "icon": "arduino", "category": "Development"},
    {"package": "sqlitebrowser", "name": "DB Browser SQLite", "desc": "GUI tool for SQLite databases.", "icon": "sqlitebrowser", "category": "Development"},

    # ---------------- Games ----------------
    {"package": "gnome-mines", "name": "Mines", "desc": "Classic minesweeper game.", "icon": "gnome-mines", "category": "Games"},
    {"package": "gnome-sudoku", "name": "Sudoku", "desc": "Classic sudoku puzzle game.", "icon": "gnome-sudoku", "category": "Games"},
    {"package": "aisleriot", "name": "Solitaire", "desc": "Classic card solitaire collection.", "icon": "aisleriot", "category": "Games"},
    {"package": "0ad", "name": "0 A.D.", "desc": "Free real-time strategy game.", "icon": "0ad", "category": "Games"},
    {"package": "supertuxkart", "name": "SuperTuxKart", "desc": "Free kart racing game.", "icon": "supertuxkart", "category": "Games"},
    {"package": "extremetuxracer", "name": "Extreme Tux Racer", "desc": "Penguin downhill racing game.", "icon": "etr", "category": "Games"},
    {"package": "frozen-bubble", "name": "Frozen Bubble", "desc": "Classic bubble shooter puzzle.", "icon": "frozen-bubble", "category": "Games"},
    {"package": "wesnoth", "name": "Battle for Wesnoth", "desc": "Turn-based fantasy strategy game.", "icon": "wesnoth", "category": "Games"},

    # ---------------- Security ----------------
    {"package": "clamav", "name": "ClamAV", "desc": "Open-source antivirus engine.", "icon": "clamav", "category": "Security"},
    {"package": "clamtk", "name": "ClamTk", "desc": "GUI front-end for ClamAV antivirus.", "icon": "clamtk", "category": "Security"},
    {"package": "keepassxc", "name": "KeePassXC", "desc": "Secure password manager.", "icon": "keepassxc", "category": "Security"},
    {"package": "gufw", "name": "Firewall Config (GUFW)", "desc": "Simple firewall manager GUI.", "icon": "gufw", "category": "Security"},
    {"package": "veracrypt", "name": "VeraCrypt", "desc": "Disk/file encryption tool.", "icon": "veracrypt", "category": "Security"},

    # ---------------- Communication / Chat ----------------
    {"package": "telegram-desktop", "name": "Telegram", "desc": "Cloud-based messaging app.", "icon": "telegram", "category": "Internet"},
    {"package": "discord", "name": "Discord", "desc": "Voice, video & text chat app.", "icon": "discord", "category": "Internet"},
    {"package": "pidgin", "name": "Pidgin", "desc": "Multi-protocol chat client.", "icon": "pidgin", "category": "Internet"},

    # ---------------- Fonts / Customization ----------------
    {"package": "papirus-icon-theme", "name": "Papirus Icons", "desc": "Modern colorful icon theme.", "icon": "papirus-icon-theme", "category": "Customization"},
    {"package": "arc-theme", "name": "Arc Theme", "desc": "Flat, modern GTK theme.", "icon": "arc-theme", "category": "Customization"},
    {"package": "materia-gtk-theme", "name": "Materia Theme", "desc": "Material design GTK theme.", "icon": "materia-gtk-theme", "category": "Customization"},
    {"package": "fonts-noto", "name": "Noto Fonts", "desc": "Wide-coverage font family.", "icon": "preferences-desktop-font", "category": "Customization"},
    {"package": "fonts-bengali", "name": "Bengali Fonts", "desc": "Font support for Bengali script.", "icon": "preferences-desktop-font", "category": "Customization"},
    {"package": "conky-all", "name": "Conky", "desc": "Desktop system info widget.", "icon": "conky", "category": "Customization"},

    # ---------------- Misc / Other ----------------
    {"package": "calibre", "name": "Calibre", "desc": "E-book manager & converter.", "icon": "calibre", "category": "Other"},
    {"package": "qalculate-gtk", "name": "Qalculate!", "desc": "Powerful scientific calculator.", "icon": "qalculate-gtk", "category": "Other"},
    {"package": "weather-wizard", "name": "Weather Wizard", "desc": "Simple weather forecast app.", "icon": "weather", "category": "Other"},
    {"package": "gnome-calculator", "name": "Calculator", "desc": "Basic system calculator.", "icon": "gnome-calculator", "category": "Other"},
    {"package": "simple-scan", "name": "Document Scanner", "desc": "Scan documents & images.", "icon": "simple-scan", "category": "Other"},
    {"package": "avahi-daemon", "name": "Network Discovery", "desc": "Local network device discovery.", "icon": "network-workgroup", "category": "Other"},
    {"package": "redshift", "name": "Redshift", "desc": "Adjust screen color by time of day.", "icon": "redshift", "category": "Other"},
    {"package": "variety", "name": "Variety", "desc": "Automatic wallpaper changer.", "icon": "variety", "category": "Customization"},
]

CATEGORIES = sorted(set(app["category"] for app in APPS))

if __name__ == "__main__":
    print(f"Total apps: {len(APPS)}")
    print(f"Categories: {CATEGORIES}")
