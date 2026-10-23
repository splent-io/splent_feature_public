"""How PUBLIC_SIDEBAR_HOME_LINK is read from the environment.

The setting is deprecated, and 2.0 removes it. Until then it is read as
before, and leaves Home out of the menu registry too (see test_menus).
"""

import pytest

from splent_io.splent_feature_public.config import inject_config


class _App:
    def __init__(self, **config):
        self.config = dict(config)


@pytest.mark.parametrize("value", ["false", "False ", "0", "no"])
def test_a_false_value_hides_the_entry(monkeypatch, value):
    monkeypatch.setenv("PUBLIC_SIDEBAR_HOME_LINK", value)
    app = _App()

    inject_config(app)

    assert app.config["PUBLIC_SIDEBAR_HOME_LINK"] is False


@pytest.mark.parametrize("value", ["true", "1", "yes"])
def test_a_true_value_shows_the_entry(monkeypatch, value):
    monkeypatch.setenv("PUBLIC_SIDEBAR_HOME_LINK", value)
    app = _App(PUBLIC_SIDEBAR_HOME_LINK=False)

    inject_config(app)

    assert app.config["PUBLIC_SIDEBAR_HOME_LINK"] is True


@pytest.mark.parametrize("value", [None, "", "  "])
def test_unset_or_empty_shows_the_entry(monkeypatch, value):
    if value is None:
        monkeypatch.delenv("PUBLIC_SIDEBAR_HOME_LINK", raising=False)
    else:
        monkeypatch.setenv("PUBLIC_SIDEBAR_HOME_LINK", value)
    app = _App()

    inject_config(app)

    assert app.config["PUBLIC_SIDEBAR_HOME_LINK"] is True


def test_unset_keeps_what_the_product_config_set(monkeypatch):
    monkeypatch.delenv("PUBLIC_SIDEBAR_HOME_LINK", raising=False)
    app = _App(PUBLIC_SIDEBAR_HOME_LINK=False)

    inject_config(app)

    assert app.config["PUBLIC_SIDEBAR_HOME_LINK"] is False
