"""
PDFIngestor module.

Provides functionality to parse PDF files containing quotes and authors.
Each line should be formatted as 'quote,author'.
Returns a list of QuoteModel instances.
"""

from typing import List
import subprocess
import os
import random

from .IngestorInterface import IngestorInterface
from QuoteEngine import QuoteModel

class PDFIngestor(IngestorInterface):
    """
    Ingestor for PDF files.

    Converts PDF files to text and parses quotes and authors from each line.
    Each line should be formatted as 'quote,author'.
    Returns a list of QuoteModel instances.
    """
    
    allowed_extensions = ['pdf']
    
    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """
        Parse a PDF file and extract quotes.

        Args:
            path (str): Path to the PDF file.

        Returns:
            List[QuoteModel]: List of QuoteModel instances parsed from the file.
        """    
        if not cls.can_ingest(path):
            raise Exception('cannot ingest exception')

        # Ensure tmp directory exists
        os.makedirs('./tmp', exist_ok=True)
        
        tmp = f'./tmp/{random.randint(0,100000000)}.txt'
        call = subprocess.call(['pdftotext', path, tmp])
        
        if not os.path.exists(tmp):
            raise IOError(f"Couldn't open text file '{tmp}'")
        
        with open(tmp, "r") as file_ref:
            quotes = []
            for line in file_ref.readlines():
                line = line.strip('\n\r').strip()
                if len(line) > 0:
                    parse = line.split(',')
                    if len(parse) >= 2:
                        new_quotes = QuoteModel(parse[0], parse[1])
                        quotes.append(new_quotes)
        os.remove(tmp)
        return quotes