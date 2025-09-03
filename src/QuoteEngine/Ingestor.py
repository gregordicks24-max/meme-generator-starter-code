"""
Ingestor module.

Provides the Importer class to delegate file parsing to the correct ingestor
based on file extension. Supports TXT, PDF, DOCX, and CSV files.
Returns a list of QuoteModel instances.
"""

from typing import List

from .IngestorInterface import IngestorInterface
from .QuoteModel import QuoteModel
from .CSVIngestor import CSVIngestor    
from .DOCXIngestor import DocxIngester
from .PDFIngestor import PDFIngestor
from QuoteEngine import TXTIngestor


class Ingestor(IngestorInterface):
    """
    Importer class that delegates file parsing to the correct ingestor.

    Uses a list of ingestor classes to parse files based on their extension.
    Returns a list of QuoteModel instances.
    """

    importers = [TXTIngestor, PDFIngestor, DocxIngester, CSVIngestor]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """
        Parse a file using the appropriate ingestor based on its extension.

        Args:
            path (str): Path to the file.

        Returns:
            List[QuoteModel]: List of QuoteModel instances parsed from the file.
        """
        for importer in cls.importers:
            if importer.can_ingest(path):
                return importer.parse(path)
        raise Exception('cannot ingest exception')