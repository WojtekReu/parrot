#!/usr/bin/env python
"""
This script is for backward compatibility. The library is used by load_book_content.py and load_translations.py.
Run downloader for nltk and install packages: dolch, punkt, averaged_perceptron_tagger, wordnet.
"""
import os

from dotenv import load_dotenv
import nltk

load_dotenv("./.env")

INSTALL_NLTK_LIBRARIES = os.environ.get("INSTALL_NLTK_LIBRARIES")
if not INSTALL_NLTK_LIBRARIES:
    exit()

NLTK_DATA = os.environ.get("NLTK_DATA")
if not NLTK_DATA:
    raise ValueError("NLTK_DATA environment variable is not set. Can not install nltk libraries.")

nltk.download("dolch", download_dir=NLTK_DATA)  # Dolch word list
nltk.download("punkt", download_dir=NLTK_DATA)  # Punkt Tokenizer Models
nltk.download(
    "averaged_perceptron_tagger", download_dir=NLTK_DATA
)  # Averaged Perceptron Tagger
nltk.download("wordnet", download_dir=NLTK_DATA)  # A Lexical Database for English
nltk.download('omw-1.4', download_dir=NLTK_DATA)  # Open Multilingual Wordnet
nltk.download('tagsets', download_dir=NLTK_DATA)
nltk.download('omw-2.0', download_dir=NLTK_DATA)
