import sys
sys.path.insert(0, "src")
from gui_styles import APP_STYLESHEET, BG, OC_ORANGE, OC_TEAL, get_stylesheet, set_theme, DARK, LIGHT

def test_colors_are_hex():
    for val in (BG, OC_ORANGE, OC_TEAL):
        assert val.startswith("#"), f"expected hex, got {val!r}"
        assert len(val) == 7

def test_stylesheet_is_nonempty_string():
    assert isinstance(APP_STYLESHEET, str)
    assert len(APP_STYLESHEET) > 200

def test_get_stylesheet():
    try:
        set_theme("dark")
        stylesheet_dark = get_stylesheet()
        assert DARK['BG'] in stylesheet_dark
        assert DARK['TEXT_PRI'] in stylesheet_dark

        set_theme("light")
        stylesheet_light = get_stylesheet()
        assert LIGHT['BG'] in stylesheet_light
        assert LIGHT['TEXT_PRI'] in stylesheet_light
    finally:
        set_theme("dark")
