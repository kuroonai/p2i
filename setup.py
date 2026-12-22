import os
from setuptools import setup

this_directory = os.path.abspath(os.path.dirname(__file__))

# Read the version without importing the package (its dependencies may not
# be installed yet at build time).
version = {}
with open(os.path.join(this_directory, 'p2i', 'version.py'), encoding='utf-8') as f:
    exec(f.read(), version)
VERSION = version['VERSION']

with open(os.path.join(this_directory, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(
    # "p2i" on PyPI belongs to an unrelated project; the import name and the
    # command are still "p2i".
    name="p2i-tool",
    version=VERSION,
    description="PDF & Image Processing Tool",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Naveen Vasudevan",
    author_email="naveenovan@gmail.com",
    url="https://github.com/kuroonai/p2i",  # Replace with your actual repository URL
    packages=["p2i"],
    package_data={"p2i": ["resources/icon/*"]},
    python_requires='>=3.9',  # Specify minimum Python version
    install_requires=[
        "Pillow>=9.0.0",
        "pypdfium2>=3.3.0",
        "reportlab>=3.6.0",
        "PyPDF2>=2.0.0",
        "pdf2image>=1.16.0",
        "tkinterdnd2>=0.3.0",
    ],
    entry_points={
        "gui_scripts": ["p2i=p2i.main:main"],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Topic :: Multimedia :: Graphics :: Editors",
        "Topic :: Office/Business",
    ],
    keywords="pdf, image, conversion, processing, resize, watermark, metadata, compress, merge, split",
    license="MIT",
    project_urls={
        "Bug Reports": "https://github.com/kuroonai/p2i/issues",
        "Source": "https://github.com/kuroonai/p2i",
    },
)