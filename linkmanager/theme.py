"""Shared colors, with system dark/high contrast support."""
from pathlib import Path
import os
import re
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QFontDatabase, QPalette
from PySide6.QtWidgets import QApplication

COLORS = {
    "light": {
        "text": "#111827", "muted": "#4B5563", "background": "#FFFFFF",
        "surface": "#FFFFFF", "alternate": "#FAFBFD", "sidebar": "#F5F6F8", "border": "#DEE3E9",
        "accent": "#2563EB", "accent_hover": "#1D4ED8", "on_accent": "#FFFFFF",
        "selection": "#E8F0FF", "hover": "#F1F4F9", "error": "#9E353D",
        "warning": "#785009", "good": "#166548", "disabled": "#78818F",
        "good_wash": "#E0F3E9", "warning_wash": "#FCF0CF", "error_wash": "#FBE8EB",
        "muted_wash": "#EDF0F4", "danger_border": "#E3C8CD",
    },
    "dark": {
        "text": "#E8EDF5", "muted": "#B3BDCC", "background": "#191E26",
        "surface": "#1C222C", "alternate": "#1E2630", "sidebar": "#151A22", "border": "#343D4B",
        "accent": "#8AB4FF", "accent_hover": "#ADCCFF", "on_accent": "#10213C",
        "selection": "#233853", "hover": "#28323F", "error": "#F6ABB2",
        "warning": "#F1CD80", "good": "#92D7B3", "disabled": "#8B97A6",
        "good_wash": "#203C31", "warning_wash": "#3B3220", "error_wash": "#422D34",
        "muted_wash": "#2B333E", "danger_border": "#66444B",
    },
}

STYLE = '''
QWidget { color: @text; font-size: 9pt; }
QMainWindow, QDialog { background: @background; }
QFrame#sidebar { background: @sidebar; border-right: 1px solid @border; }
QFrame#toolbar { background: @background; }
QFrame#inspector { border-top: 1px solid @border; background: @alternate; }
QFrame#batchbar { border-top: 1px solid @border; background: @surface; }
QWidget#mapBody, QScrollArea#mapScroll { background: @alternate; border: none; }
QLabel#title { font-size: 15pt; font-weight: 700; }
QLabel#brand { font-size: 11pt; font-weight: 700; }
QLabel#emptyTitle { font-size: 12pt; font-weight: 600; }
QLabel#section, QLabel#mapRole { font-size: 9pt; font-weight: 600; }
QLabel#mapRole, QLabel#brandMeta { color: @muted; }
QLabel#pathValue { font-family: Consolas, "Microsoft YaHei UI"; color: @text; }
QLabel#mapArrow { color: @accent; font-size: 14pt; }
QFrame#toolDivider { background: @border; }
QLabel#number { color: @text; font-weight: 600; }
QLabel#muted, QLabel#subtitle { color: @muted; }
QLabel#error, QCheckBox#danger { color: @error; }
QLabel#good { color: @good; }
QLabel#badge { color: @muted; padding: 0 4px; }
QLineEdit, QPlainTextEdit, QComboBox, QListWidget {
 background: @surface; border: 1px solid @border; border-radius: 5px;
 padding: 3px 6px; selection-background-color: @selection; selection-color: @text;
}
QLineEdit:focus, QPlainTextEdit:focus, QComboBox:focus { border: 1px solid @accent; }
QComboBox::drop-down { subcontrol-origin: padding; subcontrol-position: center right; width: 17px; border: none; }
QPushButton, QToolButton { background: @surface; border: 1px solid @border; border-radius: 5px; padding: 3px 9px; min-height: 18px; }
QPushButton:hover, QToolButton:hover { background: @hover; }
QPushButton:pressed, QToolButton:pressed { background: @selection; }
QPushButton:focus, QToolButton:focus { border: 1px solid @accent; }
QPushButton:disabled, QToolButton:disabled { color: @disabled; background: @background; }
QPushButton#primary { background: @accent; color: @on_accent; border-color: @accent; font-weight: 600; padding: 4px 12px; }
QPushButton#primary:hover { background: @accent_hover; }
QPushButton#primary:disabled { background: @selection; color: @muted; border-color: @selection; }
QPushButton#danger { color: @error; }
QPushButton#dangerAction { color: @error; background: @error_wash; border-color: @danger_border; font-weight: 600; }
QPushButton#dangerAction:hover { border-color: @error; }
QPushButton#dangerAction:disabled { color: @disabled; background: @surface; border-color: @border; }
QListWidget#projects { background: transparent; border: none; padding: 0; }
QListWidget#projects::item { padding: 5px 9px; border-radius: 3px; margin: 0 5px; }
QListWidget#projects::item:selected { background: @selection; color: @text; }
QTableWidget { background: @surface; alternate-background-color: @alternate; border: none; gridline-color: @border; selection-background-color: @selection; selection-color: @text; }
QToolButton[autoRaise="true"] { border-color: transparent; background: transparent; padding: 3px 7px; }
QToolButton[autoRaise="true"]:hover { background: @hover; border-color: @border; }
QToolButton[autoRaise="true"]:focus { border-color: @accent; }
QToolButton[autoRaise="true"]:pressed { background: @selection; }
QToolButton#remove, QPushButton#remove { color: @error; background: transparent; border: 1px solid @danger_border; }
QToolButton#remove:hover, QPushButton#remove:hover { background: @error_wash; }
QToolButton#remove:disabled, QPushButton#remove:disabled { background: transparent; color: @disabled; border-color: @border; }
QToolButton#remove:focus, QPushButton#remove:focus, QPushButton#primary:focus { border: 1px solid @text; }
QHeaderView::section { background: @sidebar; border: none; border-bottom: 1px solid @border; padding: 4px 5px; color: @muted; font-weight: 600; }
QCheckBox { spacing: 5px; }
QCheckBox::indicator { width: 14px; height: 14px; }
QScrollBar:vertical { background: @background; width: 10px; }
QScrollBar::handle:vertical { background: @border; border-radius: 3px; min-height: 30px; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QToolTip { background: @surface; color: @text; border: 1px solid @border; padding: 6px; }
QStatusBar { color: @muted; }
QMenuBar { background: @background; border-bottom: 1px solid @border; }
QMenuBar::item { padding: 3px 8px; }
QMenuBar::item:selected, QMenu::item:selected { background: @selection; }
QMenu { background: @surface; border: 1px solid @border; padding: 3px; }
QMenu::item { padding: 5px 22px; }
QMenu::separator { background: @border; height: 1px; margin: 3px 5px; }
'''


def _system_high_contrast():
    if sys.platform != "win32":
        return False
    import ctypes
    from ctypes import wintypes
    class HighContrast(ctypes.Structure):
        _fields_ = [("cbSize", wintypes.UINT), ("dwFlags", wintypes.DWORD),
                    ("lpszDefaultScheme", wintypes.LPWSTR)]
    state = HighContrast()
    state.cbSize = ctypes.sizeof(state)
    return bool(ctypes.windll.user32.SystemParametersInfoW(0x42, state.cbSize, ctypes.byref(state), 0) and state.dwFlags & 1)


def theme_color(name):
    app = QApplication.instance()
    colors = app.property("linkmanager_colors") if app else None
    return QColor((colors or COLORS["light"])[name])


def apply_theme(app, mode=None):
    for name in ("msyh.ttc", "simhei.ttf"):
        path = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / name
        if path.exists() and QFontDatabase.addApplicationFont(str(path)) >= 0:
            break
    if not app.property("linkmanager_system_palette"):
        app.setProperty("linkmanager_system_palette", app.palette())
    app.setFont(QFont("Microsoft YaHei UI", 9))
    if mode == "high_contrast" or (mode is None and _system_high_contrast()):
        app.setProperty("linkmanager_high_contrast", True)
        app.setStyleSheet("")
        app.setStyle("windows")
        # When the OS owns the contrast theme, preserve its actual palette.
        # Explicit preview/test mode uses a deterministic monochrome palette.
        palette = QPalette(app.property("linkmanager_system_palette"))
        if mode == "high_contrast":
            for role in (QPalette.ColorRole.Window, QPalette.ColorRole.Base,
                         QPalette.ColorRole.Button, QPalette.ColorRole.AlternateBase):
                palette.setColor(role, QColor("#FFFFFF"))
            for role in (QPalette.ColorRole.WindowText, QPalette.ColorRole.Text,
                         QPalette.ColorRole.ButtonText):
                palette.setColor(role, QColor("#000000"))
            palette.setColor(QPalette.ColorRole.Highlight, QColor("#000000"))
            palette.setColor(QPalette.ColorRole.HighlightedText, QColor("#FFFFFF"))
        app.setPalette(palette)
        colors = {name: palette.color(QPalette.ColorRole.Text).name() for name in COLORS["light"]}
        colors.update(background=palette.color(QPalette.ColorRole.Window).name(),
                      surface=palette.color(QPalette.ColorRole.Base).name(),
                      sidebar=palette.color(QPalette.ColorRole.Window).name(),
                      selection=palette.color(QPalette.ColorRole.Base).name(),
                      hover=palette.color(QPalette.ColorRole.Base).name(),
                      on_accent=palette.color(QPalette.ColorRole.HighlightedText).name())
        app.setProperty("linkmanager_colors", colors)
        return
    mode = mode or ("dark" if app.styleHints().colorScheme() == Qt.ColorScheme.Dark else "light")
    colors = COLORS[mode]
    app.setProperty("linkmanager_high_contrast", False)
    app.setProperty("linkmanager_colors", colors)
    app.setStyle("Fusion")
    palette = app.palette()
    for role, token in ((QPalette.ColorRole.Window, "background"), (QPalette.ColorRole.Base, "surface"),
                        (QPalette.ColorRole.WindowText, "text"), (QPalette.ColorRole.Text, "text"),
                        (QPalette.ColorRole.Button, "surface"), (QPalette.ColorRole.ButtonText, "text"),
                        (QPalette.ColorRole.Highlight, "selection"), (QPalette.ColorRole.HighlightedText, "text")):
        palette.setColor(role, QColor(colors[token]))
    app.setPalette(palette)
    app.setStyleSheet(re.sub(r"@(\w+)", lambda match: colors[match.group(1)], STYLE))
