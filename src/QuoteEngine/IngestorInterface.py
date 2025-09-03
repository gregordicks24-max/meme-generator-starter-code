"""
IngestorInterface module.

Defines the abstract base class for file ingestors.
Subclasses must implement the parse method to extract quotes from files.
"""

from abc import ABC, abstractmethod
from typing import List

from QuoteEngine import QuoteModel

class IngestorInterface(ABC):
    """
    Abstract base class for file ingestors.

    Defines the interface for parsing files and checking allowed extensions.
    Subclasses must implement the parse method.
    """

    allowed_extensions = []

    @classmethod
    def can_ingest(cls, path: str) -> bool:
        """
        Check if the file extension is allowed for ingestion.

        Args:
            path (str): Path to the file.

        Returns:
            bool: True if the extension is allowed, False otherwise.
        """
        ext = path.split('.')[-1]
        return ext in cls.allowed_extensions

    @classmethod
    @abstractmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """
        Parse the file and extract quotes.

        Args:
            path (str): Path to the file.

        Returns:
            List[QuoteModel]: List of QuoteModel instances parsed from the file.
        """
        pass