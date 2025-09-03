"""
TXTIngestor module.

Provides functionality to parse TXT files containing quotes and authors.
Each line should be formatted as 'quote,author'.
Returns a list of QuoteModel instances.
"""


from typing import List
import os

from .IngestorInterface import IngestorInterface
from QuoteEngine import QuoteModel

class TXTIngestor(IngestorInterface):  
    """
    Ingestor for TXT files.

    Parses plain text files containing quotes and authors.
    Each line should be formatted as 'quote,author'.
    Returns a list of QuoteModel instances.
    """

    allowed_extensions = ['txt']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """
        Parse a TXT file and extract quotes.

        Args:
            path (str): Path to the TXT file.

        Returns:
            List[QuoteModel]: List of QuoteModel instances parsed from the file.
        """
        if not cls.can_ingest(path):
            raise Exception('cannot ingest exception')

        quotes = []
        with open(path, 'r', encoding='utf-8') as file_ref:
            for line in file_ref.readlines():
                line = line.strip('\n\r').strip()
                if len(line) > 0:
                    parse = line.split(',')
                    if len(parse) >= 2:
                        new_quote = QuoteModel(parse[0], parse[1])
                        quotes.append(new_quote)
        return quotes