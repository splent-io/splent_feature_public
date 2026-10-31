"""How PUBLIC_HOME_TITLE, the home page's title, is resolved, as the
framework does at boot."""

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


def test_a_value_names_the_home(monkeypatch):
    monkeypatch.setenv("PUBLIC_HOME_TITLE", "Top datasets with the most feature models")

    assert _resolved()["PUBLIC_HOME_TITLE"] == (
        "Top datasets with the most feature models"
    )


def test_a_value_wins_over_the_product_config(monkeypatch):
    monkeypatch.setenv("PUBLIC_HOME_TITLE", "Latest models")

    assert _resolved(PUBLIC_HOME_TITLE="Top datasets")["PUBLIC_HOME_TITLE"] == (
        "Latest models"
    )


@pytest.mark.parametrize("value", [None, "", "  "])
def test_unset_or_empty_leaves_the_title_to_the_site(monkeypatch, value):
    if value is None:
        monkeypatch.delenv("PUBLIC_HOME_TITLE", raising=False)
    else:
        monkeypatch.setenv("PUBLIC_HOME_TITLE", value)

    assert _resolved()["PUBLIC_HOME_TITLE"] == ""


def test_unset_keeps_what_the_product_config_set(monkeypatch):
    monkeypatch.delenv("PUBLIC_HOME_TITLE", raising=False)

    assert _resolved(PUBLIC_HOME_TITLE="Top datasets")["PUBLIC_HOME_TITLE"] == (
        "Top datasets"
    )
