# p2i - PDF & Image Processing Tool

p2i is a free, open-source desktop app for everyday PDF and image work: merge, split, compress, convert, protect, watermark and organize, all from one window. It runs on Windows, Linux and macOS.

**[Website](https://kuroonai.github.io/p2i/)** · **[User manual](https://kuroonai.github.io/p2i/manual.html)**

## Install

### Installers

Download the latest version from [GitHub Releases](https://github.com/kuroonai/p2i/releases).

| System | File | How to install |
| --- | --- | --- |
| Windows 10/11 | `p2i-<version>-setup.exe` | Run it and follow the wizard, then start p2i from the Start menu. |
| Linux (x86_64) | `p2i-<version>-x86_64.AppImage` | `chmod +x p2i-*.AppImage`, then run it. |
| macOS (Apple Silicon) | `p2i-<version>-macos-arm64.dmg` | Open it and drag p2i to Applications. |

The installers are not code-signed, so Windows SmartScreen and macOS Gatekeeper ask for confirmation the first time. On macOS, right-click the app and choose Open.

### With pip

Requires Python 3.9 or newer with Tk.

```bash
pip install p2i-tool
p2i
```

The PyPI project is named `p2i-tool`; the command and the import name are `p2i`.

### From source

```bash
git clone https://github.com/kuroonai/p2i.git
cd p2i
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

On Debian/Ubuntu, install Tk first: `sudo apt-get install python3-tk`.

## Features

### PDF tools

- **Merge PDFs** — Combine several PDFs into one, in the order you choose
- **Split PDF** — Extract page ranges, specific pages, or every Nth page
- **Compress PDF** — Ghostscript, PyPDF2 or image-based methods with Low/Medium/High/Custom presets, DPI and quality controls, and a before/after size comparison
- **PDF to Image** — Convert pages to JPG, PNG, TIFF or BMP at any DPI, one file or a whole folder
- **PDF Security** — Password protection, permission controls, text and image watermarks
- **PDF Organizer** — Reorder, delete, rotate, duplicate and extract pages, and insert blank ones, with thumbnails

### Image tools

- **Image to PDF** — Build a PDF from images with page size, orientation and margin options
- **Convert Image** — Convert between PNG, JPG, BMP, WEBP, TIFF, GIF and ICO with quality controls
- **Resize Image** — Scale by percentage, exact dimensions or longest side, with aspect ratio lock
- **Batch Process** — Resize, convert, adjust (brightness, contrast, sharpness, filters) and optimize in bulk
- **Watermark** — Text or image overlay with opacity, position, rotation and tile mode
- **Metadata** — View EXIF data, copy it to the clipboard, strip it from one image or many

### Drag and drop

Drag files from your file manager onto the window and they are added to the tab that is showing: PDFs on the PDF tabs, images on the image tabs. The status bar shows whether drag and drop is available.

## Optional: Ghostscript

p2i works without any other software. For the best PDF compression, install [Ghostscript](https://www.ghostscript.com/releases/gsdnld.html):

- **Windows:** run the installer from the Ghostscript site
- **macOS:** `brew install ghostscript`
- **Debian/Ubuntu:** `sudo apt-get install ghostscript`

p2i finds Ghostscript automatically and shows its status in the Compress PDF tab and the status bar.

## Troubleshooting

- **Drag and drop does nothing on Windows** — Don't run p2i as administrator. Windows blocks drops from a normal Explorer window into an elevated app.
- **The app seems frozen on a large PDF** — It is still working. Try a lower DPI or fewer pages at a time.
- **Compression barely shrinks the file** — Install Ghostscript, or try another method. Some PDFs are already optimized.
- **A PDF cannot be opened or changed** — It may be password-protected. Remove the password in the PDF Security tab (you need the current password).
- **No output files** — Check that you can write to the output folder.

Found a bug? Open an [issue](https://github.com/kuroonai/p2i/issues).

## Development

```bash
pip install -r requirements-dev.txt

# Automated GUI tests (opens the window briefly)
python -m pytest tests

# Full pre-release check: tests, build, metadata check, then installs the
# wheel into a clean environment and starts the app from it
python tests/check_release.py
```

The code lives in the `p2i/` package; `main.py` at the top level only starts it. See [DISTRIBUTION.md](DISTRIBUTION.md) for the layout and packaging details.

### Releasing

Releases are built by [.github/workflows/release.yml](.github/workflows/release.yml):

1. Update `p2i/version.py` and `release-notes.txt`.
2. Run `python tests/check_release.py`.
3. Optionally run the Release workflow by hand from the Actions page. This builds everything and publishes nothing, so the installers can be tried first.
4. Push a tag such as `v1.1.1`.

The tag runs the tests, builds the Windows installer, the Linux AppImage, the macOS disk image and the Python package, publishes to PyPI and creates the GitHub release.

### Building the Windows installer by hand

```bash
pip install nuitka
python -m nuitka --standalone --windows-console-mode=disable \
  --windows-icon-from-ico=p2i/resources/icon/app_icon.ico \
  --enable-plugin=tk-inter --include-package=p2i --include-package-data=p2i \
  --output-filename=p2i.exe --output-dir=dist \
  --assume-yes-for-downloads main.py
```

Then compile `installer.iss` with [Inno Setup](https://jrsoftware.org/isinfo.php).

## Dependencies

- Pillow >= 9.0.0
- pypdfium2 >= 3.3.0
- PyPDF2 >= 2.0.0
- reportlab >= 3.6.0
- tkinterdnd2 >= 0.3.0

## Support

If p2i is useful to you, you can support its development through [GitHub Sponsors](https://github.com/sponsors/kuroonai).

## License

MIT. See [LICENSE](LICENSE).
