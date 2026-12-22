---
layout: manual
title: p2i user manual
description: How to install p2i and use each of its PDF and image tools.
---

# p2i user manual

p2i is a free desktop app for everyday PDF and image work. Each job has its own tab: pick the tab, add your files, choose where the result goes, and press the green button. Everything runs on your own computer; no file is uploaded anywhere.

This manual covers version 1.1.1.

## Getting started

### Install

| System | What to download | Then |
| --- | --- | --- |
| Windows 10/11 | `p2i-<version>-setup.exe` | Run it and follow the wizard |
| Linux (x86_64) | `p2i-<version>-x86_64.AppImage` | `chmod +x` the file and run it |
| macOS (Apple Silicon) | `p2i-<version>-macos-arm64.dmg` | Open it and drag p2i to Applications |

All three are on the [releases page](https://github.com/kuroonai/p2i/releases/latest). The installers are not code-signed, so Windows and macOS ask you to confirm the first time. On macOS, right-click the app and choose Open.

If you already have Python 3.9 or newer, you can install with pip instead:

```
pip install p2i-tool
p2i
```

### The window

- **Tabs** run across the top: six PDF tools on the left, six image tools on the right. In a narrow window the tabs switch to short names such as "Merge" and "PDF>Img".
- **The green button** at the bottom of each tab starts the job. **Cancel** stops a job that is running, and **Open Output Folder** shows the results.
- **The progress area** above the buttons shows what p2i is doing and reports when it is done.
- **The status bar** at the very bottom shows the version, whether drag and drop is available, and whether Ghostscript was found.

You can also reach any tab from the **View** menu.

### Add files

There are three ways to give p2i a file:

1. Press **Browse...** or **Add** on the tab.
2. Drag files from your file manager onto the window. They go to the tab that is showing: PDFs on PDF tabs, images on image tabs. Merge PDFs, PDF Organizer and the image list tabs take several files at once; the others take one.
3. Use **File → Open PDF...** or **File → Open Image...**, or pick from **File → Recent Files**.

### Where results go

Every tab has an **Output Directory** box. It starts at your Documents folder for PDFs and your Pictures folder for images, and you can change both defaults in **Edit → Preferences... → Directories**. Results are saved as new files in that folder. The one tool that changes the original is metadata stripping, which overwrites the image (see [Metadata](#metadata)).

### Keyboard shortcuts

| Keys | What it does |
| --- | --- |
| Ctrl+O | Open a PDF |
| Ctrl+I | Open an image |
| Ctrl+, | Open Preferences |
| Ctrl+Q | Quit |
| F1 | Open the built-in user guide |

## Merge PDFs

Combine multiple PDF files into a single document.

![The Merge PDFs tab](assets/screens/merge.png)

### Usage

1. Navigate to the "Merge PDFs" tab
2. Click "Add PDFs" to select the PDF files you want to merge
3. Use the "Move Up" and "Move Down" buttons to arrange the files in the desired order
4. Set the output directory and filename
5. Click "Merge PDFs" to create the merged document

### Options

- **Reordering**: Arrange PDFs in any order before merging
- **Output Selection**: Choose where to save the merged file
- **Drag and Drop**: Directly drag PDF files into the application

### Tips

- The order of PDFs in the list determines their order in the final document
- You can remove a PDF from the list by selecting it and clicking "Remove Selected"
- To clear all PDFs from the list, click "Clear All"

## Split PDF

Extract specific pages or page ranges from a PDF document.

![The Split PDF tab](assets/screens/split.png)

### Usage

1. Navigate to the "Split PDF" tab
2. Click "Browse..." to select the PDF file you want to split
3. Click "Get Page Count" to see the total number of pages
4. Choose a split mode (Page Range, Single Pages, or Extract Every N Pages)
5. Set the output directory
6. Click "Split PDF" to extract the specified pages

### Split Modes

- **Page Range**: Extract a continuous range of pages (e.g., pages 5-10)
- **Single Pages**: Extract specific pages by number (e.g., 1,3,5-7)
- **Extract Every N Pages**: Extract pages at regular intervals (e.g., every 2nd page)

### Tips

- You can preview the PDF structure before splitting by checking the page count
- For complex extractions, use the "Single Pages" mode with comma-separated values and ranges
- The output will be saved with a filename indicating the extracted pages

## Compress PDF

Reduce the file size of PDF documents while maintaining reasonable quality.

![The Compress PDF tab](assets/screens/compress.png)

### Usage

1. Navigate to the "Compress PDF" tab
2. Click "Browse..." to select the PDF file you want to compress
3. Choose the compression preset (Low, Medium, High, or Custom)
4. Select the compression method (Auto, Ghostscript, Image-based, or Direct)
5. Set the output directory and filename
6. Click "Compress PDF" to create the optimized document

### Compression Levels

- **Low**: Better quality, larger file size
- **Medium**: Balanced quality and size
- **High**: Lower quality, smaller file size
- **Custom**: Set the DPI and image quality yourself

### Compression Methods

- **Auto**: Analyzes content and selects the best method
- **Ghostscript**: Usually the best results; needs [Ghostscript](https://www.ghostscript.com/releases/gsdnld.html) installed (p2i detects it automatically)
- **Image-based**: Best for PDFs with many images or graphics
- **Direct**: Best for text-heavy documents

### Tips

- If your PDF contains both text and images, the "Auto" method usually produces the best results
- Check the original and compressed file sizes to see the reduction
- For very large PDFs, compression may take several minutes

## PDF to Image

Convert PDF pages to image files in various formats.

![The PDF to Image tab](assets/screens/pdf-to-image.png)

### Usage

1. Navigate to the "PDF to Image" tab
2. Click "Browse..." to select the PDF file you want to convert
3. Click "Get Page Count" to see the total number of pages
4. Set the page range, DPI, and output format
5. Set the output directory
6. Click "Convert PDF to Images" to start the conversion

### Options

- **Page Range**: Choose which pages to convert
- **DPI**: Set the resolution of the output images (72-600 DPI)
- **Format**: Choose the image format (JPG, PNG, TIFF, BMP)
- **Quality**: Adjust the quality setting for JPG output (10-100%)

### Batch Mode

For converting multiple PDFs:

1. Check "Batch Mode"
2. Select a folder containing PDF files
3. Set output options
4. Click "Convert PDF to Images" to process all PDFs

### Tips

- Higher DPI values result in larger, more detailed images
- Preview a single page before converting all pages to check quality
- For web use, 72-150 DPI is usually sufficient
- For printing, consider 300 DPI or higher
- No extra software is needed: p2i renders PDF pages itself

## PDF Security

Add or remove password protection and watermarks from PDF documents.

![The PDF Security tab](assets/screens/security.png)

### Usage

1. Navigate to the "PDF Security" tab
2. Click "Browse..." to select the PDF file you want to modify
3. Choose a security operation (No Password Changes, Add Password Protection, or Remove Password Protection)
4. Configure security settings or watermark options
5. Set the output directory and filename
6. Click "Process PDF" to create the secured or watermarked document

### Security Operations

- **Add Password Protection**: Set owner and/or user passwords with customizable permissions
- **Remove Password Protection**: Remove existing password protection (requires the current password)
- **Watermarking**: Add text or image watermarks with adjustable position, opacity, and rotation

### Permission Options

When adding password protection, you can control:
- Printing permissions
- Content copying permissions
- Modification permissions

### Watermark Options

- **Type**: Text or image watermark
- **Position**: Center, top-left, top-right, bottom-left, or bottom-right
- **Opacity**: Control watermark transparency (10-100%)
- **Rotation**: Adjust watermark angle (0-360°)

### Tips

- The owner password allows full access to the PDF, while the user password restricts actions based on permissions
- If you leave the owner password blank, p2i sets a random one, so the restrictions cannot be removed with an empty password
- If encryption fails, p2i stops with an error and saves nothing, so you never get an unprotected file by mistake
- For watermarks to be visible but not intrusive, use 20-40% opacity
- Diagonal watermarks (45° rotation) are harder to remove
- Store secure passwords safely, as they cannot be recovered if lost

## PDF Organizer

Visually organize pages from one or more PDF documents, add blank pages, and create a new arranged PDF.

![The PDF Organizer tab](assets/screens/organizer.png)

### Usage

1. Navigate to the "PDF Organizer" tab
2. Click "Add PDFs" to select the PDF files you want to organize
3. Use the page thumbnails or preview to navigate through pages
4. Rearrange, delete, or add pages as needed
5. Set the output directory and filename
6. Click "Save Organized PDF" to create the new document

### Page Operations

- **Delete Page**: Remove the current page
- **Insert Blank Page**: Add a blank page before the current page
- **Insert Blank After**: Add a blank page after the current page
- **Rotate Page**: Rotate pages left or right (90° increments)
- **Extract Page**: Save the current page as a separate PDF
- **Duplicate Page**: Create a copy of the current page
- **Move to Position**: Move the current page to a specific position

### Navigation and View

- **Previous/Next**: Navigate between pages
- **Zoom Controls**: Adjust the page preview size
- **Thumbnails View**: See all pages at once in the "Pages" tab
- **Drag and Drop**: Reorder pages by dragging thumbnails

### Tips

- Use the "PDF Files" tab to manage source documents
- Use the "Pages" tab to see and rearrange individual pages
- For complex documents, add blank pages where needed for printing considerations
- Preview each page to ensure proper orientation before saving

## Image to PDF

Convert one or more image files to a PDF document.

![The Image to PDF tab](assets/screens/image-to-pdf.png)

### Usage

1. Navigate to the "Image to PDF" tab
2. Click "Add Images" to select the image files you want to convert
3. Use the "Move Up" and "Move Down" buttons to arrange the images in the desired order
4. Set page size, orientation, and margin options
5. Set the output directory and filename
6. Click "Create PDF from Images" to generate the PDF

### Options

- **Page Size**: Choose from standard sizes (A4, Letter, Legal, etc.)
- **Orientation**: Portrait or landscape
- **Margin**: Set margins in millimeters
- **Image Quality**: Adjust quality for the embedded images (10-100%)

### Preview

- Click "Preview Selected Image" to see how an image will appear in the PDF
- The preview shows the image with the current page settings

### Tips

- Images are resized to fit the page while maintaining their aspect ratio
- For best results, use high-resolution images
- To create multi-page PDFs, add all images in the desired order
- For consistent page layout, use images with similar dimensions

## Convert Image

Convert images between formats with full control over quality settings.

![The Convert Image tab](assets/screens/convert-image.png)

### Usage

1. Navigate to the "Convert Image" tab
2. Click "Add Images" or "Add Folder" to select images
3. Choose the output format (PNG, JPG, BMP, WEBP, TIFF, GIF, ICO)
4. Adjust format-specific quality settings (JPEG quality, WebP quality, PNG compression)
5. Set the output directory
6. Click "Convert Images" to process

### Supported Formats

- **JPEG**: Lossy compression with quality slider (10-100)
- **PNG**: Lossless with compression level (0-9)
- **WebP**: Modern format with quality slider (10-100)
- **BMP**: Uncompressed bitmap
- **TIFF**: Versatile format supporting multiple color modes
- **GIF**: Limited color palette, good for simple graphics
- **ICO**: Windows icon format (outputs 256x256)

### Tips

- Enable "Preserve transparency" when converting from PNG/WEBP to formats that support alpha
- When converting to JPEG, transparent areas are filled with white
- Batch convert entire folders by using "Add Folder"

## Resize Image

Scale images by percentage, exact dimensions, or maximum dimension with aspect ratio control.

![The Resize Image tab](assets/screens/resize-image.png)

### Usage

1. Navigate to the "Resize Image" tab
2. Add images individually or by folder
3. Choose resize mode: By Percentage, Exact Dimensions, or Max Dimension
4. Select a resampling method (LANCZOS, BICUBIC, BILINEAR, NEAREST)
5. Set the output format and directory
6. Click "Resize Images"

### Resize Modes

- **By Percentage**: Scale to 5-200% of original size
- **Exact Dimensions**: Set specific width and height (optionally maintain aspect ratio)
- **Max Dimension**: Constrain the longest side to a maximum pixel count

### Tips

- LANCZOS resampling gives the best quality for downscaling
- NEAREST is fastest but produces blocky results — use only for pixel art
- Enable "Maintain aspect ratio" to prevent distortion

## Batch Process

Process multiple images with the same operations at once.

![The Batch Process tab](assets/screens/batch-process.png)

### Usage

1. Navigate to the "Batch Process" tab
2. Click "Browse..." to select the directory containing images
3. Choose the operation type (resize, convert, adjust, or optimize)
4. Configure the operation-specific settings
5. Set the output directory
6. Click "Process Images" to start batch processing

### Operation Types

- **Resize**: Change image dimensions using various methods
- **Convert**: Change image format with quality options
- **Adjust**: Modify brightness, contrast, and apply filters
- **Optimize**: Reduce file size for web/sharing

### Resize Options

- **Percentage**: Resize to a percentage of original size
- **Dimensions**: Set specific width and height
- **Max Dimension**: Set maximum width or height while maintaining aspect ratio

### Format Conversion

- Convert images to JPG, PNG, TIFF, BMP, or WebP
- Adjust quality and compression settings for each format

### Image Adjustments

- **Brightness**: Lighten or darken images (0.1-2.0)
- **Contrast**: Increase or decrease contrast (0.1-2.0)
- **Sharpness**: Adjust image sharpness (0.1-2.0)
- **Filters**: Apply effects like blur, sharpen, or edge enhancement

### Tips

- Use "Select Image for Preview" to test settings on a single image before processing all files
- For web images, the "Optimize" operation with 70-80% quality is usually a good balance
- Batch processing can handle hundreds of images at once
- Use meaningful filenames in the output to identify processed images

## Watermark

Add text or image watermarks to multiple images at once.

![The Watermark tab](assets/screens/watermark.png)

### Usage

1. Navigate to the "Watermark" tab
2. Add the images you want to watermark
3. Choose watermark type: Text or Image
4. Configure settings (opacity, position, rotation)
5. Set the output directory
6. Click "Apply Watermark"

### Text Watermark Options

- **Text content**: The watermark text to display
- **Font size**: Size of the watermark text (8-200)

### Image Watermark Options

- **Watermark image**: Select a PNG/JPG to use as the watermark
- **Scale**: Size of watermark relative to base image (5-100%)

### Common Options

- **Opacity**: Transparency level (0 = invisible, 255 = fully opaque)
- **Position**: Center, top-left, top-right, bottom-left, or bottom-right
- **Rotation**: Angle in degrees (-180 to 180)
- **Tile mode**: Repeat the watermark across the entire image

### Tips

- For subtle watermarks, use 80-128 opacity
- Tile mode with low opacity and diagonal rotation is effective for copyright protection
- White text with moderate opacity works well on most images

## Metadata

View, copy, and strip EXIF metadata from images.

![The Metadata tab](assets/screens/metadata.png)

### Usage

1. Navigate to the "Metadata" tab
2. Click "Browse..." to select an image
3. View basic image info (format, dimensions, color mode, file size)
4. Browse all EXIF/metadata tags in the table

### Actions

- **Copy All to Clipboard**: Copy all metadata as text for pasting into reports
- **Strip All Metadata**: Remove all EXIF data from the current image (overwrites the file)
- **Batch Strip Metadata**: Select multiple images and remove metadata from all of them

### Tips

- Stripping metadata removes GPS location, camera info, and other potentially sensitive data
- Always back up images before stripping metadata, as the operation overwrites the original file
- GPS coordinates, camera model, and date taken are common EXIF fields to check for privacy

## Preferences and settings

Open **Edit → Preferences...** to change:

- **General:** how many recent files to remember, whether to confirm before overwriting a file, and whether to remember the last folders you used.
- **Directories:** the default output folders for PDFs and for images.
- **Dependencies:** whether Ghostscript was found, and where.

p2i keeps these in `settings.json` in a `.p2i` folder in your home directory (`%USERPROFILE%\.p2i` on Windows, `~/.p2i` on macOS and Linux). Delete that file to go back to the defaults.

## Ghostscript

p2i works without any other software. Ghostscript is an optional free program that gives the Compress PDF tab its best results.

- **Windows:** download and run the installer from [ghostscript.com](https://www.ghostscript.com/releases/gsdnld.html)
- **macOS:** `brew install ghostscript`
- **Debian/Ubuntu:** `sudo apt-get install ghostscript`

Restart p2i afterwards. The status bar should say "GS: Found". **Help → Ghostscript Setup** has the same instructions inside the app.

## Troubleshooting

### "File not found" error when opening a PDF
- Ensure the file path doesn't contain special characters
- Check if you have read permissions for the file
- Try moving the file to a different location

### Application doesn't start
- Verify you have the correct version for your operating system
- Check if your antivirus isn't blocking the application
- On Linux, make sure the AppImage is executable (`chmod +x`)

### Slow performance with large files
- For PDFs larger than 50MB, operations may take longer
- Try closing other applications to free up memory
- For batch operations, process fewer files at once

### PDF is password-protected
- You'll need the correct password to modify protected PDFs
- Use the "PDF Security" tab to remove the password (if you know it)

### Drag and drop does nothing
- Check the status bar: it says whether drag and drop is available
- On Windows, do not run p2i as administrator
- Drop the kind of file the open tab works with (PDFs on PDF tabs, images on image tabs)

### Compression results are poor
- Install Ghostscript for the best results (Help → Ghostscript Setup)
- Try a different compression method; some PDFs are already optimized

## Getting help

If you encounter issues not covered here:

1. Check the [GitHub Issues](https://github.com/kuroonai/p2i/issues) page for similar problems
2. Use the "Report Bugs" section in the "Contribute" dialog to submit a detailed report
3. Include error messages and steps to reproduce the issue

## License

p2i is free software under the [MIT License](https://github.com/kuroonai/p2i/blob/master/LICENSE). You may use, change and share it, including commercially, as long as the copyright notice stays with it.
