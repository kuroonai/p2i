"""PDF to Image must work with nothing installed beyond the Python packages."""
import os

from PIL import Image
from reportlab.pdfgen import canvas


def make_pdf(path, pages):
    c = canvas.Canvas(str(path), pagesize=(200, 100))
    for i in range(pages):
        c.drawString(20, 50, f"page {i + 1}")
        c.showPage()
    c.save()
    return str(path)


def test_page_count(app, tmp_path):
    tab = app.pdf_to_image_tab
    tab.pdf_path.set(make_pdf(tmp_path / "three.pdf", 3))
    tab.get_page_count()
    app.root.update()
    assert tab.total_pages == 3
    assert tab.end_page.get() == 3


def test_convert_page_range_to_png(app, tmp_path):
    tab = app.pdf_to_image_tab
    tab.pdf_path.set(make_pdf(tmp_path / "three.pdf", 3))
    out = tmp_path / "out"
    out.mkdir()
    tab.output_dir.set(str(out))
    tab.format.set("png")
    tab.dpi.set(144)
    tab.start_page.set(2)
    tab.end_page.set(3)
    tab.conversion_canceled = False

    tab._single_convert()
    app.root.update()

    files = sorted(os.listdir(out / "three"))
    assert files == ["three_2.png", "three_3.png"]
    with Image.open(out / "three" / "three_2.png") as img:
        assert img.size == (400, 200)   # 200x100 pt at 144 dpi


def test_convert_to_jpeg(app, tmp_path):
    tab = app.pdf_to_image_tab
    tab.pdf_path.set(make_pdf(tmp_path / "one.pdf", 1))
    out = tmp_path / "out"
    out.mkdir()
    tab.output_dir.set(str(out))
    tab.format.set("jpg")
    tab.dpi.set(72)
    tab.start_page.set(1)
    tab.end_page.set(1)
    tab.conversion_canceled = False

    tab._single_convert()
    app.root.update()

    with Image.open(out / "one" / "one.jpg") as img:
        assert img.format == "JPEG" and img.size == (200, 100)
