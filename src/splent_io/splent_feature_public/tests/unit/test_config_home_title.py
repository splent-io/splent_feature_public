"""How PUBLIC_HOME_TITLE, the home page's title, is read from the environment."""

import pytest

from splent_io.splent_feature_public.config import inject_config


class _App:
    def __init__(self, **config):
        self.config = dict(config)


def test_a_value_names_the_home(monkeypatch):
    monkeypatch.setenv(
        "PUBLIC_HOME_TITLE", "  Top datasets with the most feature models "
    )
    app = _App()

    inject_config(app)

    assert (
        app.config["PUBLIC_HOME_TITLE"] == "Top datasets with the most feature models"
    )


def test_a_value_wins_over_the_product_config(monkeypatch):
    monkeypatch.setenv("PUBLIC_HOME_TITLE", "Latest models")
    app = _App(PUBLIC_HOME_TITLE="Top datasets")

    inject_config(app)

    assert app.config["PUBLIC_HOME_TITLE"] == "Latest models"


@pytest.mark.parametrize("value", [None, "", "  "])
def test_unset_or_empty_leaves_the_title_to_the_site(monkeypatch, value):
    if value is None:
        monkeypatch.delenv("PUBLIC_HOME_TITLE", raising=False)
    else:
        monkeypatch.setenv("PUBLIC_HOME_TITLE", value)
    app = _App()

    inject_config(app)

    assert app.config["PUBLIC_HOME_TITLE"] == ""


def test_unset_keeps_what_the_product_config_set(monkeypatch):
    monkeypatch.delenv("PUBLIC_HOME_TITLE", raising=False)
    app = _App(PUBLIC_HOME_TITLE="Top datasets")

    inject_config(app)

    assert app.config["PUBLIC_HOME_TITLE"] == "Top datasets"
