"""Password protection must really protect, or fail loudly."""
import pytest
from PyPDF2 import PdfReader, PdfWriter


def writer_for(pdf_path):
    writer = PdfWriter()
    for page in PdfReader(pdf_path).pages:
        writer.add_page(page)
    return writer


def test_blank_owner_password_is_not_left_empty(app, sample_files, tmp_path):
    tab = app.pdf_security_tab
    tab.user_password.set("open-me")
    tab.owner_password.set("")
    writer = writer_for(sample_files["pdfs"][0])

    tab._apply_password(writer)
    out = tmp_path / "secured.pdf"
    with open(out, "wb") as f:
        writer.write(f)

    reader = PdfReader(str(out))
    assert reader.is_encrypted
    assert not reader.decrypt("")          # neither password is empty
    assert reader.decrypt("open-me")


def test_encryption_failure_stops_before_saving(app, sample_files, tmp_path, monkeypatch):
    tab = app.pdf_security_tab

    def broken(self, *args, **kwargs):
        raise RuntimeError("cannot encrypt")

    monkeypatch.setattr(PdfWriter, "encrypt", broken)
    monkeypatch.setattr(tab.frame.winfo_toplevel(), "after", lambda *a, **k: None)
    tab.pdf_path.set(sample_files["pdfs"][0])
    tab.operation_mode.set("add_password")
    tab.add_watermark.set(False)
    tab.user_password.set("open-me")
    out = tmp_path / "secured.pdf"

    with pytest.raises(Exception, match="cannot encrypt"):
        tab._process_pdf(str(out))
    assert not out.exists()


def test_encryption_failure_is_shown_to_the_user(app, sample_files, tmp_path, monkeypatch):
    tab = app.pdf_security_tab
    monkeypatch.setattr(PdfWriter, "encrypt",
                        lambda self, *a, **k: (_ for _ in ()).throw(RuntimeError("cannot encrypt")))
    tab.pdf_path.set(sample_files["pdfs"][0])
    tab.operation_mode.set("add_password")
    tab.add_watermark.set(False)
    tab.user_password.set("open-me")
    out = tmp_path / "secured.pdf"
    app.shown_dialogs.clear()

    tab._processing_thread(str(out))
    app.root.update()

    assert not out.exists()
    assert any(kind == "showerror" and "cannot encrypt" in str(args)
               for kind, args in app.shown_dialogs)
