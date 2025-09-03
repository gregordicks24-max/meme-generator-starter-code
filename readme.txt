# Meme Generator

A Python project to generate memes by combining random quotes from various file formats (TXT, CSV, DOCX, PDF) with random images.

## Features

- Extracts quotes from TXT, CSV, DOCX, and PDF files (using Xpdf tools, not Poppler).
- Generates memes by overlaying quotes on images.
- Web interface using Flask.
- Command-line meme generation.

## Installation

1. **Clone the repository:**
   ```
   git clone https://github.com/yourusername/meme-generator-starter-code.git
   cd meme-generator-starter-code/src
   ```

2. **Install dependencies:**
   ```
   pip install -r ../requirements.txt
   ```

3. **Install Xpdf tools for PDF support:**
   - Download Xpdf tools for Windows from [https://www.xpdfreader.com/download.html](https://www.xpdfreader.com/download.html)
   - Extract the ZIP file (e.g. to `C:\xpdf-tools`)
   - Add the `bin64` folder to your system PATH.

## Usage

### Command Line

Generate a meme with a random image and quote:
```bash
python meme.py
```

Generate a meme with your own image and quote:
```bash
python meme.py --path ./path/to/image.jpg --body "Your quote" --author "Author Name"
```

### Web App

Start the Flask web server:
```bash
python app.py
```
Open [http://localhost:5000](http://localhost:5000) in your browser.

## Project Structure

```
src/
  app.py                # Flask web app
  meme.py               # CLI meme generator
  QuoteEngine/          # Quote ingestion and meme engine modules
    __init__.py
    CSVIngestor.py
    DOCXIngestor.py
    PDFIngestor.py
    TXTIngestor.py
    QuoteModel.py
    Ingestor.py
    IngestorInterface.py
    QuoteEnginModul.py
_data/
  photos/               # Images for memes
  DogQuotes/            # Quote files (TXT, CSV, DOCX, PDF)
```

## Requirements

- Python 3.8+
- Pillow
- Flask
- pandas
- python-docx

## License

MIT License
## Credits

- Starter code by Udacity
- Xpdf for PDF parsing
- Pillow for image manipulation