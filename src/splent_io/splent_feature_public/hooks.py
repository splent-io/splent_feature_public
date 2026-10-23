from splent_framework.hooks.template_hooks import register_template_hook
from flask import current_app, url_for


def home_sidebar_link():
    # The menu registry has Home too (see register_menus). This hook stays
    # for one minor, for the shells that still fill their sidebar from
    # layout.sidebar.top; a shell draws one or the other.
    #
    # Off when the product sets PUBLIC_SIDEBAR_HOME_LINK to false, typically
    # because its logo already links the home page. Returning nothing keeps
    # the callback in the slot, so other features' entries keep their place.
    if not current_app.config.get("PUBLIC_SIDEBAR_HOME_LINK", True):
        return ""
    return (
        '<li class="sidebar-item">'
        f'<a class="sidebar-link" href="{url_for("public.index")}">'
        '<i class="align-middle" data-feather="home"></i> '
        '<span class="align-middle">Home</span>'
        "</a>"
        "</li>"
    )


register_template_hook("layout.sidebar.top", home_sidebar_link)
