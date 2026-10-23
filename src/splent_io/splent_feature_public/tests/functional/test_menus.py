"""Home in the menu registry.

Home was a hook in layout.sidebar.top that each shell had to draw, and a
product dropped it with PUBLIC_SIDEBAR_HOME_LINK. public now registers it
first in the site section, which visitors and accounts both see, and a
product drops it by key like any other entry. The setting still leaves it
out, with a warning that 2.0 removes it.

The product under test may set PUBLIC_SIDEBAR_HOME_LINK or hide Home, so
each test registers the entry itself into a copy of the registry.
"""

import logging

import pytest
from splent_framework.nav import menu_registry
from splent_framework.nav.menu_registry import menu_sections

from splent_io.splent_feature_public import register_menus


class _App:
    def __init__(self, **config):
        self.config = dict(config)


@pytest.fixture
def registry(test_app, monkeypatch):
    """The sidebar's entries without Home, restored when the test ends,
    and none of the product's hide or order."""
    items = {key: item for key, item in menu_registry._items.items() if key != "home"}
    monkeypatch.setattr(menu_registry, "_items", items)
    monkeypatch.setitem(test_app.config, menu_registry.LAYOUT_MENU_CONFIG, {})
    return items


def test_home_is_registered_first_in_the_site_section(registry):
    register_menus(_App(PUBLIC_SIDEBAR_HOME_LINK=True))

    home = registry["home"]
    assert home.section == "site"
    assert home.order == 0
    assert home.endpoint == "public.index"
    assert home.icon == "home"


def test_without_the_setting_home_is_registered(registry):
    register_menus(_App())

    assert "home" in registry


def test_a_visitor_sees_home_at_the_top_of_the_site_section(test_app, registry):
    register_menus(_App(PUBLIC_SIDEBAR_HOME_LINK=True))

    with test_app.test_request_context("/"):
        sections = {section["key"]: section for section in menu_sections()}

    site = sections["site"]
    assert site["label"] == ""
    home = site["entries"][0]
    assert home["key"] == "home"
    assert home["url"] == "/"
    assert home["active"] is True


def test_the_deprecated_setting_leaves_home_out_and_says_so(registry, caplog):
    with caplog.at_level(logging.WARNING, logger="splent_io.splent_feature_public"):
        register_menus(_App(PUBLIC_SIDEBAR_HOME_LINK=False))

    assert "home" not in registry
    assert "PUBLIC_SIDEBAR_HOME_LINK is deprecated" in caplog.text
    assert 'hide = ["home"]' in caplog.text
