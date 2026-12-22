"""Dropping files on the window must reach the tab that is showing."""
import os

import pytest


class DropEvent:
    """What tkdnd hands to a <<Drop>> handler: a Tcl list of paths."""

    def __init__(self, paths):
        self.data = " ".join("{%s}" % p.replace("\\", "/") for p in paths)


def drop(app, paths):
    app.dnd_manager._on_drop(DropEvent(paths))
    app.root.update()


def same(paths):
    return [os.path.normcase(os.path.normpath(p)) for p in paths]


def test_drag_drop_is_available(app):
    assert app.dnd_manager.is_available()


def test_drop_pdfs_on_merge_tab(app, select_tab, sample_files):
    select_tab("merge")
    drop(app, sample_files["pdfs"])
    assert same(app.pdf_merge_tab.pdf_paths) == same(sample_files["pdfs"])


def test_drop_images_on_image_to_pdf_tab(app, select_tab, sample_files):
    select_tab("image_to_pdf")
    drop(app, sample_files["images"])
    assert same(app.image_to_pdf_tab.images_paths) == same(sample_files["images"])


@pytest.mark.parametrize("tab", ["split", "compress", "pdf_to_image", "security"])
def test_drop_single_pdf_sets_path(app, select_tab, sample_files, tab):
    select_tab(tab)
    drop(app, sample_files["pdfs"][:1])
    tab_obj = getattr(app, {"split": "pdf_split_tab", "compress": "pdf_compress_tab",
                            "pdf_to_image": "pdf_to_image_tab",
                            "security": "pdf_security_tab"}[tab])
    assert same([tab_obj.pdf_path.get()]) == same(sample_files["pdfs"][:1])


def test_drop_image_on_metadata_tab(app, select_tab, sample_files):
    select_tab("metadata")
    drop(app, sample_files["images"][:1])
    assert same([app.image_metadata_tab.image_path.get()]) == same(sample_files["images"][:1])


def test_unsupported_file_is_reported_not_crashing(app, select_tab, tmp_path):
    select_tab("merge")
    before = list(app.pdf_merge_tab.pdf_paths)
    other = tmp_path / "notes.txt"
    other.write_text("hi")
    drop(app, [str(other)])
    assert app.pdf_merge_tab.pdf_paths == before
    assert any(kind == "showwarning" for kind, _ in app.shown_dialogs)


@pytest.mark.parametrize("target", ["window", "tab"])
def test_drop_through_tkdnd_layer(app, select_tab, sample_files, target):
    """Drive tkdnd's own Windows handlers, the way its DLL does on a real drop.

    This covers what the fake event above skips: that our widgets are
    registered as drop targets and that the <<Drop>> binding fires.
    """
    if app.root.tk.call("tk", "windowingsystem") != "win32":
        pytest.skip("uses tkdnd's Windows entry points")
    select_tab("merge")
    app.pdf_merge_tab.pdf_paths.clear()
    app.pdf_merge_tab.pdf_listbox.delete(0, "end")

    widget = app.root if target == "window" else app.pdf_merge_tab.frame
    call = app.root.tk.call
    x, y = widget.winfo_rootx() + 5, widget.winfo_rooty() + 5
    call("::tkdnd::olednd::HandleDragEnter", widget._w, ("CF_HDROP",), ("copy",), (), x, y, ())
    call("::tkdnd::olednd::HandleDrop", widget._w, (), x, y, "CF_HDROP",
         tuple(sample_files["pdfs"]))
    app.root.update()

    assert same(app.pdf_merge_tab.pdf_paths) == same(sample_files["pdfs"])
