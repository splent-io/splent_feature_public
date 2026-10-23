"""The "Home" entry public puts at the top of the product sidebar.

A product whose logo already leads home had to remove the callback by name
to drop the entry. PUBLIC_SIDEBAR_HOME_LINK turns it off instead, and leaves
the rest of the slot alone.

The hook stays for one minor beside the menu registry's Home (see
test_menus), for the shells that still draw layout.sidebar.top, and so does
the setting, which is deprecated.
"""

from flask import render_template_string

TOP_OF_SIDEBAR = '{{ render_template_hooks("layout.sidebar.top") }}'


def _sidebar_top(test_app):
    with test_app.test_request_context("/"):
        return render_template_string(TOP_OF_SIDEBAR)


def test_the_home_entry_shows_by_default(test_app, monkeypatch):
    monkeypatch.setitem(test_app.config, "PUBLIC_SIDEBAR_HOME_LINK", True)

    sidebar = _sidebar_top(test_app)

    assert '<a class="sidebar-link" href="/">' in sidebar
    assert '<span class="align-middle">Home</span>' in sidebar


def test_the_setting_hides_the_home_entry(test_app, monkeypatch):
    monkeypatch.setitem(test_app.config, "PUBLIC_SIDEBAR_HOME_LINK", False)

    sidebar = _sidebar_top(test_app)

    assert '<span class="align-middle">Home</span>' not in sidebar


def test_hiding_the_entry_keeps_the_callback_in_the_slot(test_app, monkeypatch):
    from splent_framework.hooks.template_hooks import get_template_hooks
    from splent_io.splent_feature_public.hooks import home_sidebar_link

    monkeypatch.setitem(test_app.config, "PUBLIC_SIDEBAR_HOME_LINK", False)

    assert home_sidebar_link in get_template_hooks("layout.sidebar.top")
