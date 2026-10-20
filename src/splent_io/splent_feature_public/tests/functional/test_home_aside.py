"""The home page's side column, home.aside.

A feature with something to show beside the home's sections (counters, a
call to action) had no slot for it, so a product overrode the whole home
template to get a second column. The home now splits into two columns only
when something renders in home.aside, and looks exactly as before otherwise.
"""

import pytest

from splent_framework.hooks import template_hooks
from splent_framework.hooks.template_hooks import register_template_hook


def _section():
    return '<section class="container section probe-section">A section</section>'


def _aside():
    return '<div class="probe-aside">Beside the sections</div>'


def _declines():
    return ""


@pytest.fixture
def home_slots(monkeypatch):
    """home.section and home.aside holding only what the test registers.

    The product under test may already fill both slots, so each test starts
    from empty ones and the registry is restored afterwards.
    """
    hooks = {name: list(entries) for name, entries in template_hooks._hooks.items()}
    hooks["home.section"] = []
    hooks["home.aside"] = []
    monkeypatch.setattr(template_hooks, "_hooks", hooks)


def _home(test_client):
    response = test_client.get("/")
    assert response.status_code == 200
    return response.get_data(as_text=True)


def test_without_an_aside_the_sections_keep_the_full_width(test_client, home_slots):
    register_template_hook("home.section", _section)

    page = _home(test_client)

    assert "probe-section" in page
    assert "home-columns" not in page


def test_an_aside_puts_the_sections_and_the_aside_side_by_side(test_client, home_slots):
    register_template_hook("home.section", _section)
    register_template_hook("home.aside", _aside)

    page = _home(test_client)

    assert '<div class="container home-columns">' in page
    main = page.index('class="home-columns__main"')
    aside = page.index('class="home-columns__aside"')
    assert main < page.index("probe-section") < aside < page.index("probe-aside")


def test_an_aside_that_renders_nothing_keeps_one_column(test_client, home_slots):
    register_template_hook("home.section", _section)
    register_template_hook("home.aside", _declines)

    page = _home(test_client)

    assert "probe-section" in page
    assert "home-columns" not in page


def test_an_aside_without_sections_takes_the_whole_width(test_client, home_slots):
    register_template_hook("home.aside", _aside)

    page = _home(test_client)

    assert "home-columns--aside-only" in page
    assert "home-columns__main" not in page
    assert "probe-aside" in page


def test_the_columns_stylesheet_is_linked_and_served(test_client, home_slots):
    page = _home(test_client)

    assert "/public/css/home.css" in page
    stylesheet = test_client.get("/public/css/home.css")
    assert stylesheet.status_code == 200
    assert stylesheet.mimetype == "text/css"
    assert ".home-columns" in stylesheet.get_data(as_text=True)
