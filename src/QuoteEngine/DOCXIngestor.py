"""
DOCXIngestor module.

Provides functionality to parse DOCX files containing quotes and authors.
Each paragraph should be formatted as 'quote,author'.
Returns a list of QuoteModel instances.
"""

from typing import List

import docx
from .IngestorInterface import IngestorInterface
from QuoteEngine import QuoteModel

class DocxIngester(IngestorInterface):
    """
    Ingestor for DOCX files.

    Parses DOCX files containing quotes and authors.
    Each paragraph should be formatted as 'quote,author'.
    Returns a list of QuoteModel instances.
    """

    allowed_extensions = ['docx']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """
        Parse a DOCX file and extract quotes.

        Args:
            path (str): Path to the DOCX file.

        Returns:
            List[QuoteModel]: List of QuoteModel instances parsed from the file.
        """
        if not cls.can_ingest(path):
            raise Exception('cannot ingest exception')

        Quotes = []
        doc = docx.Document(path)

        for para in doc.paragraphs:
            if para.text != "":
                parse = para.text.split(',')
                if len(parse) >= 2:
                    new_quotes = QuoteModel(parse[0], parse[1])
                    Quotes.append(new_quotes)

        return Quotes