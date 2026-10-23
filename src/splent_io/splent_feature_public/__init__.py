import logging

from flask_babel import lazy_gettext as _l
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.nav.menu_registry import register_menu_item

logger = logging.getLogger(__name__)

public_bp = create_blueprint(__name__)


def init_feature(app):
    from splent_framework.assets.asset_registry import register_asset

    # The two-column home (home.section beside home.aside). Registered with
    # the other feature stylesheets, so a skin, which loads later, can
    # restyle the columns. The rules only apply to markup the home renders
    # when some feature contributes to home.aside.
    register_asset(
        "css", "public.assets", order=100, subfolder="css", filename="home.css"
    )
    register_menus(app)


def register_menus(app):
    """Home, first in the site section of the application shell's sidebar.

    A product drops it with hide = ["home"] in its [tool.splent.layout.menu].
    PUBLIC_SIDEBAR_HOME_LINK, which did that for the hook in hooks.py, still
    leaves Home out of the registry too, and says it is deprecated: 2.0
    removes it. hide only reaches a shell that draws the registry, so the
    warning tells a product still on the hook to keep the setting until its
    shell moves.
    """
    if not app.config.get("PUBLIC_SIDEBAR_HOME_LINK", True):
        logger.warning(
            "PUBLIC_SIDEBAR_HOME_LINK is deprecated and splent_feature_public "
            "2.0 removes it. Once the product's shell draws the menu "
            'registry, put hide = ["home"] in [tool.splent.layout.menu] of '
            "the product's pyproject.toml instead. A shell that still draws "
            "layout.sidebar.top needs the setting until then."
        )
        return
    register_menu_item(
        "home",
        _l("Home"),
        endpoint="public.index",
        icon="home",
        section="site",
        order=0,
    )


def inject_context_vars(app):
    return {}
