"""
QuoteModel module.

Defines the QuoteModel class to encapsulate a quote's author and text body.
"""

class QuoteModel:
    """A model to encapsulate a quote's author and text body."""

    def __init__(self, body: str, author: str):        
        """
        Initialize a QuoteModel instance.

        Args:
            body (str): The text of the quote.
            author (str): The author of the quote.
        """
        self.body = body
        self.author = author

    def __repr__(self):
        """
        Return a string representation of the QuoteModel instance.

        Returns:
            str: The formatted quote and author.
        """
        return f'"{self.body}" - {self.author}'