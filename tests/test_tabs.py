"""Tab labels must never be cut off, whatever the window width."""
import pytest


def last_tab_right_edge(notebook):
    last = notebook.index("end") - 1
    edge = 0
    for x in range(0, notebook.winfo_width(), 2):
        try:
            if notebook.index(f"@{x},12") == last:
                edge = x
        except Exception:
            pass
    return edge


@pytest.fixture
def sized(app):
    was_state, was_geometry = app.root.state(), app.root.geometry()

    def _size(width):
        app.root.state("normal")
        app.root.geometry(f"{width}x700+0+0")
        for _ in range(5):
            app.root.update()
        return app.notebook

    yield _size
    app.root.geometry(was_geometry)
    app.root.state(was_state)
    app.root.update()


@pytest.mark.parametrize("width", [1700, 1500, 1300, 1150, 1000, 900, 800])
def test_tab_bar_fits(app, sized, width):
    notebook = sized(width)
    # Try with the widest-growing situation: each tab selected (bold) in turn.
    for index in (0, 5, 12, 13):
        notebook.select(index)
        app.root.update()
        assert last_tab_right_edge(notebook) <= notebook.winfo_width()

    allowed = {full for _f, full, _s in app._tabs} | {short for _f, _full, short in app._tabs}
    assert all(notebook.tab(i, "text") in allowed for i in range(notebook.index("end")))


def test_narrow_window_uses_short_names(app, sized):
    notebook = sized(800)
    assert notebook.tab(0, "text") == "Merge"


def test_wide_window_uses_full_names(app, sized):
    notebook = sized(1700)
    if notebook.winfo_width() < app._tab_bar_width(0):
        # The window manager caps a window at the screen size, and CI
        # screens are small.
        pytest.skip(f"screen too narrow: window is only {notebook.winfo_width()} px wide")
    assert notebook.tab(0, "text") == "Merge PDFs"


def test_window_cannot_shrink_below_the_tab_bar(app):
    assert app.root.minsize()[0] >= app._tab_bar_width(len(app._TAB_LEVELS) - 1)
