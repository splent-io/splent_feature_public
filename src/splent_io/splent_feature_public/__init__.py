from splent_framework.blueprints.base_blueprint import create_blueprint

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


def inject_context_vars(app):
    return {}
