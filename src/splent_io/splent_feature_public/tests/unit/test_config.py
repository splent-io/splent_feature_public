"""How PUBLIC_SIDEBAR_HOME_LINK is resolved, as the framework does at boot.

The setting is deprecated, and 2.0 removes it. Until then it is read as
before, and leaves Home out of the menu registry too (see test_menus).
"""

import tomllib
from pathlib import Path

import pytest
from flask import Flask

from splent_io.splent_feature_public.config import inject_config

schema = pytest.importorskip("splent_framework.params.schema")
runtime = pytest.importorskip("splent_framework.params.runtime")

PYPROJECT = Path(__file__).resolve().parents[5] / "pyproject.toml"


def _resolved(**product):
    """app.config after the boot, with ``product`` the values the product's
    [tool.splent.config] decides."""
    if not PYPROJECT.is_file():
        pytest.skip("an installed package ships no pyproject.toml")
    declared = schema.read_pyproject(
        "splent_feature_public", tomllib.loads(PYPROJECT.read_text())
    )
    app = Flask(__name__)
    registry = runtime.ParamRegistry(product)
    registry.add(declared)
    app.extensions[runtime.PARAMS_KEY] = registry
    inject_config(app)
    runtime.resolve_feature(app, "splent_io.splent_feature_public")
    return app.config


@pytest.mark.parametrize("value", ["false", "False ", "0", "no"])
def test_a_false_value_hides_the_entry(monkeypatch, value):
    monkeypatch.setenv("PUBLIC_SIDEBAR_HOME_LINK", value)

    assert _resolved()["PUBLIC_SIDEBAR_HOME_LINK"] is False


@pytest.mark.parametrize("value", ["true", "1", "yes"])
def test_a_true_value_shows_the_entry(monkeypatch, value):
    monkeypatch.setenv("PUBLIC_SIDEBAR_HOME_LINK", value)

    assert _resolved()["PUBLIC_SIDEBAR_HOME_LINK"] is True


@pytest.mark.parametrize("value", [None, "", "  "])
def test_unset_or_empty_shows_the_entry(monkeypatch, value):
    if value is None:
        monkeypatch.delenv("PUBLIC_SIDEBAR_HOME_LINK", raising=False)
    else:
        monkeypatch.setenv("PUBLIC_SIDEBAR_HOME_LINK", value)

    assert _resolved()["PUBLIC_SIDEBAR_HOME_LINK"] is True


def test_unset_keeps_what_the_product_set(monkeypatch):
    monkeypatch.delenv("PUBLIC_SIDEBAR_HOME_LINK", raising=False)

    assert (
        _resolved(PUBLIC_SIDEBAR_HOME_LINK=False)["PUBLIC_SIDEBAR_HOME_LINK"] is False
    )
