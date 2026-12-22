"""The app starts and every tab can be shown."""


def test_every_tab_can_be_selected(app):
    for name, index in app._tab_indices.items():
        app.notebook.select(index)
        app.root.update()
        assert app.notebook.index(app.notebook.select()) == index, name


def test_version_is_shown_in_status_bar(app):
    from p2i.version import VERSION
    assert VERSION in app.status_bar.cget("text")
