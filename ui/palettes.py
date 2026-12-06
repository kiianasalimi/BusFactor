"""Colours of the "Dusk" look: deep blue-grey surfaces with soft lavender and indigo accents.

Each decision is drawn as a stop on the project's route. Lavender marks what to do next and where you are; the first
explainer on a stop is drawn in the text colour and the second in indigo. There is no red: a decision only one person can
explain is amber, like every other warning. Status colours (mint covered, amber attention, grey nobody yet) keep their meaning.

The stylesheet (ui/theme.py) only uses the CSS variables written by css_vars(). Streamlit's own widgets take their colours
from .streamlit/config.toml, which must carry the same values (see streamlit_theme()). Contrast rules are checked in
tests/test_palettes.py.
"""
from __future__ import annotations

DUSK = {
    "bg": "#152039",          # deep background
    "surface": "#24324F",     # main surface: cards
    "surface2": "#1B2843",    # quiet fill: inputs, quotes
    "side": "#111A2F",        # sidebar
    "side2": "#2A386F",       # sidebar: the selected page (indigo)
    "sea": "#1B2843",         # the route map panel
    "line": "#374664",        # secondary surface: hairlines and borders
    "line_strong": "#646E8F", # border / divider
    "ink": "#F5F7FB",         # primary text
    "muted": "#BCC3CF",       # secondary text
    "route": "#9CA1F4",       # primary accent, lavender: buttons, the current page, the next step
    "route_text": "#9CA1F4",  # the accent as text
    "on_route": "#152039",    # text on the accent
    "second": "#7E86DB",      # support accent, indigo: the second explainer, arrows
    "second_text": "#959CEA", # the support accent as text (lighter, to stay readable on cards)
    "ok": "#62D7A2", "ok_bg": "#1D4540",         # success mint
    "risk": "#E3B866", "risk_bg": "#4B3E27",     # amber: a decision only one person can explain (no red in this theme)
    "warn": "#E3B866", "warn_bg": "#4B3E27",     # amber: attention
    "idle": "#A3ABC2", "idle_bg": "#2F3B58",
    "on_status": "#152039",   # dark text on a filled status colour
    "shadow": "rgba(0,0,0,.35)",
}

THEMES = {"dusk": DUSK}

# One colour per member, like the lines of a metro map (white initials on each).
MEMBER_COLORS = ["#1F5FA8", "#0B6F80", "#B4541A", "#2E7D32", "#6A47B0", "#8A6D00"]

FONT_URL = ("https://fonts.googleapis.com/css2?family=Overpass:ital,wght@0,400;0,600;0,800;1,400"
            "&family=Overpass+Mono:wght@500&display=swap")


def css_vars() -> str:
    """`:root` variables for the theme (the page is dark, so form controls and scrollbars are too)."""
    block = " ".join(f"--bf-{k.replace('_', '-')}: {v};" for k, v in DUSK.items())
    return f":root {{ {block} color-scheme: dark; }}\n"


def streamlit_theme() -> dict[str, str]:
    """The values .streamlit/config.toml must carry in [theme]."""
    return {"primaryColor": DUSK["route"], "backgroundColor": DUSK["bg"], "secondaryBackgroundColor": DUSK["surface2"],
            "textColor": DUSK["ink"]}


def streamlit_sidebar_theme() -> dict[str, str]:
    """The values .streamlit/config.toml must carry in [theme.sidebar]."""
    return {"backgroundColor": DUSK["side"], "secondaryBackgroundColor": DUSK["surface"], "textColor": DUSK["ink"]}


def luminance(hex_color: str) -> float:
    r, g, b = (int(hex_color.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def f(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)
