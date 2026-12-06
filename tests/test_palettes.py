"""The Dusk theme stays readable, and Streamlit's own theme uses the same colours."""

import tomllib
from pathlib import Path

from ui import palettes
from ui.theme import CSS

ROOT = Path(__file__).resolve().parents[1]
P = palettes.DUSK
SURFACES = ("bg", "surface", "surface2", "side", "side2", "sea")


def test_text_is_readable_on_every_surface():
    for fg in ("ink", "muted", "route_text", "second_text"):
        for bg in SURFACES:
            if bg == "side2" and fg == "second_text":
                continue                                   # the selected sidebar page never uses the indigo text colour
            assert palettes.contrast(P[fg], P[bg]) >= 4.5, (fg, bg, round(palettes.contrast(P[fg], P[bg]), 2))


def test_status_colours_read_on_the_page_and_on_their_own_tint():
    for status in ("ok", "risk", "warn", "idle"):
        for bg in ("bg", "surface", "sea"):
            assert palettes.contrast(P[status], P[bg]) >= 4.5, (status, bg)
        assert palettes.contrast(P[status], P[status + "_bg"]) >= 4.5, status


def test_dark_text_is_readable_on_the_accent_and_on_filled_status_colours():
    assert palettes.contrast(P["on_route"], P["route"]) >= 4.5
    for status in ("ok", "risk"):
        assert palettes.contrast(P["on_status"], P[status]) >= 4.5, status


def test_the_support_accent_is_visible_as_a_line():
    assert palettes.contrast(P["second"], P["surface"]) >= 3.0 and palettes.contrast(P["second"], P["sea"]) >= 3.0


def test_white_initials_read_on_every_member_colour():
    for color in palettes.MEMBER_COLORS:
        assert palettes.contrast("#FFFFFF", color) >= 4.5, color


def test_the_stylesheet_uses_the_dusk_variables():
    assert CSS.count("<style>") == 1 and CSS.rstrip().endswith("</style>")
    assert "--bf-bg: #152039" in CSS and "--bf-route: #9CA1F4" in CSS and "color-scheme: dark" in CSS
    assert "prefers-color-scheme" not in CSS                       # one theme, whatever the system setting
    assert "__VARS__" not in CSS and "__FONTS__" not in CSS and "Overpass" in CSS


def test_streamlit_theme_matches_the_palette():
    config = tomllib.loads((ROOT / ".streamlit" / "config.toml").read_text(encoding="utf-8"))
    assert config["theme"]["base"] == "dark"
    for key, value in palettes.streamlit_theme().items():
        assert config["theme"][key] == value, key
    for key, value in palettes.streamlit_sidebar_theme().items():
        assert config["theme"]["sidebar"][key] == value, key
