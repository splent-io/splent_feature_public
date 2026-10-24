"""PUBLIC_HOME_TITLE, the home page's title.

The home was always titled with the site's name and tagline, so a product
whose home leads with something else, a list of its top items say, could
only rename it by drawing public/index.html again. The setting names it,
and the shell writes it into <title> and, in an app shell, into the
page's heading. Empty, the home keeps the site's name and tagline.

The product under test may set PUBLIC_HOME_TITLE, so each test sets it.
"""

import re

from flask import render_template_string

TOP_DATASETS = "Top datasets with the most feature models"


def _title(test_client):
    """The home's <title>, and the whole page."""
    response = test_client.get("/")
    assert response.status_code == 200
    page = response.get_data(as_text=True)
    return re.search(r"<title>(.*?)</title>", page, re.S).group(1).strip(), page


def _site_title(app):
    """The site's name and tagline, as the shell's ``site`` says them."""
    with app.test_request_context("/"):
        return render_template_string("{{ site.name }} — {{ site.tagline }}")


def test_by_default_the_home_is_titled_with_the_site(test_client, monkeypatch):
    app = test_client.application
    monkeypatch.setitem(app.config, "PUBLIC_HOME_TITLE", "")

    title, _ = _title(test_client)

    # The shell may add the site's name after the page's, and drops the
    # dash of a site with no tagline.
    assert title.startswith(_site_title(app).rstrip(" —"))


def test_the_setting_names_the_home(test_client, monkeypatch):
    app = test_client.application
    monkeypatch.setitem(app.config, "PUBLIC_HOME_TITLE", TOP_DATASETS)

    title, page = _title(test_client)

    assert title.startswith(TOP_DATASETS)
    assert _site_title(app) not in title
    # An app shell heads the page with its title as well.
    for heading in re.findall(r"<h1[^>]*>(.*?)</h1>", page, re.S):
        assert _site_title(app) not in heading


def test_the_title_is_text(test_client, monkeypatch):
    monkeypatch.setitem(
        test_client.application.config, "PUBLIC_HOME_TITLE", "Models & <b>more</b>"
    )

    title, page = _title(test_client)

    assert title.startswith("Models &amp; &lt;b&gt;more&lt;/b&gt;")
    assert "<b>more</b>" not in page
