"""
public feature configuration.

Injects environment variables into Flask app.config.
Add your feature's env vars here so the framework can track them.

[tool.splent.config_schema] in pyproject.toml declares each one's type. A
framework that reads it (1.22.0 and later) resolves them itself right after
inject_config, so a value of the wrong type stops the start there instead
of keeping the default below. An older one leaves them to this module.

To regenerate from source code: splent feature:inject-config splent_feature_public
"""

import os


def inject_config(app):
    # The "Home" entry this feature puts at the top of the product sidebar.
    # A product whose logo already leads home turns it off here instead of
    # removing the callback by name. Deprecated, and 2.0 removes it: once
    # the product's shell draws the menu registry, hide = ["home"] in its
    # [tool.splent.layout.menu] replaces it. An unset or empty value keeps
    # the entry, which is what every product got before the setting
    # existed, so a blank line in a .env cannot quietly remove it. A value
    # the product's own config.py already set is kept unless the
    # environment says otherwise.
    home_link = os.getenv("PUBLIC_SIDEBAR_HOME_LINK", "").strip().lower()
    if home_link:
        app.config["PUBLIC_SIDEBAR_HOME_LINK"] = home_link not in ("0", "false", "no")
    else:
        app.config.setdefault("PUBLIC_SIDEBAR_HOME_LINK", True)

    # The home page's title, in the browser tab and in the heading a shell
    # draws for the page (the band of an app shell). Empty keeps the site's
    # name and tagline, the title every home had before the setting, so a
    # product that says nothing sees no change. A product whose home leads
    # with something else, a list of its top items say, names it after that.
    # A value the product's own config.py already set is kept unless the
    # environment says otherwise.
    home_title = os.getenv("PUBLIC_HOME_TITLE", "").strip()
    if home_title:
        app.config["PUBLIC_HOME_TITLE"] = home_title
    else:
        app.config.setdefault("PUBLIC_HOME_TITLE", "")
