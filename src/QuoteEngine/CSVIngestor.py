from typing import List
import pandas

from .IngestorInterface import IngestorInterface
from QuoteEngine import QuoteModel

class CSVIngestor(IngestorInterface):
    """
    Ingestor for CSV files.

    This class parses CSV files containing quotes and authors.
    Each row should have 'body' and 'author' columns.
    Returns a list of QuoteModel instances.
    """
    allowed_extensions = ['csv']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        if not cls.can_ingest(path):
            raise Exception('cannot ingest exception')

        quote = []
        df = pandas.read_csv(path,header=0)
        
        for index, row in df.iterrows():
            new_quote = QuoteModel(row['body'], row['author'])
            quote.append(new_quote)

        return quote