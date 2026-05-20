#!/usr/bin/env python3
"""Build the local Zed port of JW Sandeman's Cyberpunk 2077 VS Code theme.

No third-party dependencies. The point of this file is not to pretend VS Code
keys work in Zed. It maps the source palette onto Zed's documented v0.2.0 theme
surface and keeps unsupported VS Code-only details out of the output.
"""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "sources" / "vscode" / "cyberpunk2077-color-theme.json"
THEME_OUT = ROOT / "themes" / "cyberpunk2077.json"


def load_jsonc(path: Path) -> dict:
    text = path.read_text()
    out: list[str] = []
    in_string = False
    escape = False
    i = 0

    while i < len(text):
        char = text[i]
        if in_string:
            out.append(char)
            if escape:
                escape = False
            elif char == "\\":
                escape = True
            elif char == '"':
                in_string = False
            i += 1
            continue

        if char == '"':
            in_string = True
            out.append(char)
            i += 1
            continue

        if char == "/" and i + 1 < len(text) and text[i + 1] == "/":
            while i < len(text) and text[i] not in "\r\n":
                i += 1
            continue

        out.append(char)
        i += 1

    return json.loads("".join(out))


def normalize_hex(value: str) -> str:
    if not isinstance(value, str) or not value.startswith("#"):
        return value
    return "#" + value[1:].upper()


def with_alpha(value: str, alpha: str) -> str:
    base = normalize_hex(value)
    if len(base) == 9:
        base = base[:7]
    return f"{base}{alpha.upper()}"


source = load_jsonc(SOURCE)
colors = source["colors"]


def color(key: str, fallback: str) -> str:
    return normalize_hex(colors.get(key, fallback))


palette = source.get("cyberpunk2077", {})
base_palette = [normalize_hex(c) for c in palette.get("base", [])]

bg_deep = color("activityBar.background", "#1B1C22")
bg = color("editor.background", "#272932")
surface = color("editorGroupHeader.tabsBackground", "#272932")
cyan = "#37EBF3"
yellow = "#FDF500"
green = "#2CF6B3"
blue = "#0E79B2"
magenta = "#CB1DCD"
pink = "#E455AE"
purple = "#9370DB"
comment = "#6272A4"
red = color("editorError.foreground", "#EDAF97")
orange = "#E55934"
white = "#FFFFFF"


syntax = {
    "attribute": {"color": cyan, "font_style": "italic"},
    "boolean": {"color": orange},
    "comment": {"color": comment},
    "comment.doc": {"color": comment, "font_style": "italic"},
    "constant": {"color": cyan},
    "constant.builtin": {"color": cyan, "font_style": "italic"},
    "constructor": {"color": pink},
    "embedded": {"color": green},
    "emphasis": {"color": yellow, "font_style": "italic"},
    "emphasis.strong": {"color": purple, "font_weight": 700},
    "enum": {"color": pink, "font_style": "italic"},
    "function": {"color": green},
    "hint": {"color": color("editorInfo.foreground", "#37EBF370")},
    "keyword": {"color": blue},
    "label": {"color": pink},
    "link_text": {"color": blue},
    "link_uri": {"color": pink},
    "number": {"color": orange},
    "operator": {"color": magenta},
    "predictive": {"color": purple},
    "preproc": {"color": blue},
    "primary": {"color": yellow},
    "property": {"color": with_alpha(cyan, "CC")},
    "punctuation": {"color": blue},
    "punctuation.bracket": {"color": blue},
    "punctuation.delimiter": {"color": blue},
    "punctuation.list_marker": {"color": pink},
    "punctuation.special": {"color": cyan},
    "string": {"color": yellow},
    "string.escape": {"color": blue},
    "string.regex": {"color": yellow},
    "string.special": {"color": green},
    "string.special.symbol": {"color": green, "font_style": "italic"},
    "tag": {"color": blue},
    "tag.doctype": {"color": comment},
    "text.literal": {"color": green},
    "title": {"color": cyan, "font_weight": 700},
    "type": {"color": pink, "font_style": "italic"},
    "type.builtin": {"color": pink, "font_style": "italic"},
    "variable": {"color": cyan},
    "variable.parameter": {"color": purple, "font_style": "italic"},
    "variable.special": {"color": cyan, "font_style": "italic"},
    "variant": {"color": purple},
}


base_style = {
    "accents": base_palette
    or [
        bg,
        cyan,
        purple,
        pink,
        green,
        blue,
        red,
        yellow,
    ],
    "background": bg_deep,
    "background.appearance": "opaque",
    "border": color("contrastBorder", surface),
    "border.disabled": color("panel.border", "#27293260"),
    "border.focused": cyan,
    "border.selected": green,
    "border.transparent": color("scrollbar.shadow", "#27293200"),
    "border.variant": color("panel.border", "#27293260"),
    "conflict": magenta,
    "conflict.background": with_alpha(magenta, "22"),
    "conflict.border": color("editorOverviewRuler.warningForeground", "#CB1DCD70"),
    "created": green,
    "created.background": with_alpha(green, "22"),
    "created.border": color("editorGutter.addedBackground", "#9370DB60"),
    "deleted": red,
    "deleted.background": color("diffEditor.removedTextBackground", "#EDAF9720"),
    "deleted.border": color("editorGutter.deletedBackground", "#EDAF9760"),
    "drop_target.background": color("tab.inactiveBackground", "#37EBF320"),
    "editor.active_line.background": color("editor.lineHighlightBackground", "#27293250"),
    "editor.active_line_number": color("editorLineNumber.activeForeground", cyan),
    "editor.active_wrap_guide": cyan,
    "editor.background": bg,
    "editor.document_highlight.bracket_background": with_alpha(magenta, "33"),
    "editor.document_highlight.read_background": color("editor.selectionBackground", "#37EBF330"),
    "editor.document_highlight.write_background": with_alpha(magenta, "33"),
    "editor.foreground": color("editor.foreground", yellow),
    "editor.gutter.background": bg,
    "editor.highlighted_line.background": color("editor.lineHighlightBackground", "#27293250"),
    "editor.indent_guide": color("editorIndentGuide.background", "#9370DB70"),
    "editor.indent_guide_active": color("editorIndentGuide.activeBackground", purple),
    "editor.invisible": color("editorWhitespace.foreground", "#FDF50040"),
    "editor.line_number": color("editorLineNumber.foreground", purple),
    "editor.subheader.background": surface,
    "editor.wrap_guide": color("editorRuler.foreground", purple),
    "element.active": color("tab.activeBackground", "#37EBF350"),
    "element.background": color("dropdown.background", surface),
    "element.disabled": color("badge.background", "#27293230"),
    "element.hover": color("statusBarItem.hoverBackground", "#37EBF320"),
    "element.selected": color("tab.activeBackground", "#37EBF350"),
    "elevated_surface.background": color("menu.background", "#272932F8"),
    "error": red,
    "error.background": color("diffEditor.removedTextBackground", "#EDAF9720"),
    "error.border": color("inputValidation.errorBorder", "#EDAF9750"),
    "ghost_element.active": color("tab.activeBackground", "#37EBF350"),
    "ghost_element.background": "#00000000",
    "ghost_element.disabled": color("badge.background", "#27293230"),
    "ghost_element.hover": color("statusBarItem.hoverBackground", "#37EBF320"),
    "ghost_element.selected": color("tab.inactiveBackground", "#37EBF320"),
    "hidden": comment,
    "hidden.background": with_alpha(comment, "18"),
    "hidden.border": with_alpha(comment, "40"),
    "hint": color("editorInfo.foreground", "#37EBF370"),
    "hint.background": with_alpha(cyan, "18"),
    "hint.border": color("inputValidation.infoBorder", "#37EBF350"),
    "icon": yellow,
    "icon.accent": cyan,
    "icon.disabled": comment,
    "icon.muted": with_alpha(cyan, "80"),
    "icon.placeholder": color("input.placeholderForeground", "#FDF50060"),
    "ignored": with_alpha(cyan, "80"),
    "ignored.background": with_alpha(cyan, "14"),
    "ignored.border": with_alpha(cyan, "30"),
    "info": cyan,
    "info.background": with_alpha(cyan, "20"),
    "info.border": color("inputValidation.infoBorder", "#37EBF350"),
    "link_text.hover": color("textLink.activeForeground", yellow),
    "modified": color("gitDecoration.modifiedResourceForeground", "#20BF55"),
    "modified.background": color("diffEditor.insertedTextBackground", "#9370DB15"),
    "modified.border": color("editorGutter.modifiedBackground", "#37EBF360"),
    "pane.focused_border": color("editorGroup.border", green),
    "pane_group.border": color("panel.border", "#27293260"),
    "panel.background": color("panel.background", bg_deep),
    "panel.focused_border": color("panelTitle.activeBorder", cyan),
    "panel.indent_guide": color("tree.indentGuidesStroke", purple),
    "panel.indent_guide_active": cyan,
    "panel.indent_guide_hover": green,
    "players": [
        {"cursor": cyan, "background": with_alpha(cyan, "24"), "selection": with_alpha(cyan, "30")},
        {"cursor": yellow, "background": with_alpha(yellow, "22"), "selection": with_alpha(yellow, "30")},
        {"cursor": green, "background": with_alpha(green, "22"), "selection": with_alpha(green, "30")},
        {"cursor": pink, "background": with_alpha(pink, "22"), "selection": with_alpha(pink, "30")},
        {"cursor": purple, "background": with_alpha(purple, "22"), "selection": with_alpha(purple, "30")},
        {"cursor": red, "background": with_alpha(red, "22"), "selection": with_alpha(red, "30")},
    ],
    "predictive": purple,
    "predictive.background": with_alpha(purple, "18"),
    "predictive.border": with_alpha(purple, "60"),
    "renamed": purple,
    "renamed.background": with_alpha(purple, "18"),
    "renamed.border": with_alpha(purple, "60"),
    "scrollbar.thumb.background": color("scrollbarSlider.background", "#37EBF3BB"),
    "scrollbar.thumb.border": color("scrollbar.shadow", "#27293200"),
    "scrollbar.thumb.hover_background": color("scrollbarSlider.hoverBackground", "#37EBF3EE"),
    "scrollbar.track.background": color("scrollbar.shadow", "#27293200"),
    "scrollbar.track.border": color("scrollbar.shadow", "#27293200"),
    "search.match_background": color("editor.findMatchHighlightBackground", "#37EBF393"),
    # Zed exposes only status_bar.background here, not a status-bar foreground.
    # A VS Code-style yellow status bar would hide Zed text/icons, so keep it dark.
    "status_bar.background": bg_deep,
    "success": green,
    "success.background": with_alpha(green, "22"),
    "success.border": color("editorGutter.addedBackground", "#9370DB60"),
    "surface.background": color("sideBar.background", bg_deep),
    "syntax": syntax,
    "tab.active_background": color("tab.activeBackground", "#37EBF350"),
    "tab.inactive_background": color("tab.inactiveBackground", "#37EBF320"),
    "tab_bar.background": color("editorGroupHeader.tabsBackground", surface),
    "terminal.ansi.background": color("terminal.ansiBlack", bg),
    "terminal.ansi.black": color("terminal.ansiBlack", surface),
    "terminal.ansi.blue": color("terminal.ansiBlue", cyan),
    "terminal.ansi.bright_black": color("terminal.ansiBrightBlack", cyan),
    "terminal.ansi.bright_blue": color("terminal.ansiBrightBlue", cyan),
    "terminal.ansi.bright_cyan": color("terminal.ansiBrightCyan", pink),
    "terminal.ansi.bright_green": color("terminal.ansiBrightGreen", green),
    "terminal.ansi.bright_magenta": color("terminal.ansiBrightMagenta", magenta),
    "terminal.ansi.bright_red": color("terminal.ansiBrightRed", red),
    "terminal.ansi.bright_white": color("terminal.ansiBrightWhite", cyan),
    "terminal.ansi.bright_yellow": color("terminal.ansiBrightYellow", magenta),
    "terminal.ansi.cyan": color("terminal.ansiCyan", pink),
    "terminal.ansi.dim_black": "#191A21",
    "terminal.ansi.dim_blue": with_alpha(cyan, "80"),
    "terminal.ansi.dim_cyan": with_alpha(pink, "80"),
    "terminal.ansi.dim_green": with_alpha(green, "80"),
    "terminal.ansi.dim_magenta": with_alpha(magenta, "80"),
    "terminal.ansi.dim_red": with_alpha(red, "80"),
    "terminal.ansi.dim_white": with_alpha(cyan, "80"),
    "terminal.ansi.dim_yellow": with_alpha(yellow, "80"),
    "terminal.ansi.green": color("terminal.ansiGreen", purple),
    "terminal.ansi.magenta": color("terminal.ansiMagenta", magenta),
    "terminal.ansi.red": color("terminal.ansiRed", red),
    "terminal.ansi.white": color("terminal.ansiWhite", cyan),
    "terminal.ansi.yellow": color("terminal.ansiYellow", magenta),
    "terminal.background": bg,
    "terminal.bright_foreground": white,
    "terminal.dim_foreground": comment,
    "terminal.foreground": yellow,
    "text": yellow,
    "text.accent": cyan,
    "text.disabled": comment,
    "text.muted": with_alpha(cyan, "80"),
    "text.placeholder": color("input.placeholderForeground", "#FDF50060"),
    "title_bar.background": color("titleBar.activeBackground", bg_deep),
    "title_bar.inactive_background": color("titleBar.inactiveBackground", bg),
    "toolbar.background": bg_deep,
    "unreachable": comment,
    "unreachable.background": with_alpha(comment, "18"),
    "unreachable.border": with_alpha(comment, "40"),
    "warning": magenta,
    "warning.background": with_alpha(magenta, "20"),
    "warning.border": color("inputValidation.warningBorder", "#CB1DCD50"),
}


blur_style = deepcopy(base_style)
blur_style.update(
    {
        "background.appearance": "blurred",
        "background": with_alpha(bg_deep, "DD"),
        "surface.background": with_alpha(bg_deep, "CC"),
        "panel.background": with_alpha(bg_deep, "CC"),
        "title_bar.background": with_alpha(bg_deep, "CC"),
        "title_bar.inactive_background": with_alpha(bg, "CC"),
        "toolbar.background": with_alpha(bg_deep, "CC"),
        "tab_bar.background": with_alpha(surface, "CC"),
        "elevated_surface.background": with_alpha(surface, "F2"),
        "status_bar.background": with_alpha(bg_deep, "CC"),
    }
)


theme_family = {
    "$schema": "https://zed.dev/schema/themes/v0.2.0.json",
    "name": "Cyberpunk 2077",
    "author": "JW Sandeman; Zed port by David Lai",
    "themes": [
        {
            "name": "Cyberpunk 2077",
            "appearance": "dark",
            "style": base_style,
        },
        {
            "name": "Cyberpunk 2077 (Blur)",
            "appearance": "dark",
            "style": blur_style,
        },
    ],
}

THEME_OUT.write_text(json.dumps(theme_family, indent=2) + "\n")
print(THEME_OUT)
