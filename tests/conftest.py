"""Shared fixtures: one real (hidden) app window, isolated from the user's settings."""
import os
import sys
import threading

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture(scope="session")
def app(tmp_path_factory):
    # Keep ~/.p2i/settings.json of the real user untouched.
    home = tmp_path_factory.mktemp("home")
    os.environ["USERPROFILE"] = os.environ["HOME"] = str(home)

    from tkinter import messagebox

    # A modal dialog would hang the test run; record instead of showing.
    shown = []
    for name in ("showinfo", "showwarning", "showerror"):
        setattr(messagebox, name, lambda *a, _n=name, **k: shown.append((_n, a)))
    for name in ("askyesno", "askokcancel"):
        setattr(messagebox, name, lambda *a, **k: False)

    # Tabs do slow work on worker threads that report back to Tk. Without a
    # running mainloop that is not allowed, so run that work inline instead.
    real_start = threading.Thread.start
    threading.Thread.start = lambda self: self.run()

    from p2i import main

    root = main.create_root()
    application = main.P2IApp(root)
    application.shown_dialogs = shown
    root.update()
    yield application
    root.destroy()
    threading.Thread.start = real_start


@pytest.fixture
def select_tab(app):
    def _select(name):
        app.notebook.select(app._tab_indices[name])
        app.root.update()
    return _select


@pytest.fixture(scope="session")
def sample_files(tmp_path_factory):
    """Two PDFs and two PNGs in a folder whose name contains a space."""
    from PIL import Image
    from reportlab.pdfgen import canvas

    folder = tmp_path_factory.mktemp("drop files")
    pdfs, images = [], []
    for i in range(2):
        pdf = folder / f"doc {i}.pdf"
        c = canvas.Canvas(str(pdf))
        c.drawString(100, 700, f"page of doc {i}")
        c.save()
        pdfs.append(str(pdf))

        img = folder / f"pic {i}.png"
        Image.new("RGB", (40, 30), (200, 50 * i, 50)).save(img)
        images.append(str(img))
    return {"pdfs": pdfs, "images": images}
