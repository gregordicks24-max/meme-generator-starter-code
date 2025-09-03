from PIL import Image, ImageDraw, ImageFont
import os
import random

class MemeEngine:
    """A simple Meme Engine to create memes by combining images and text."""

    def __init__(self, output_dir):
        """Initialize MemeEngine with an output directory."""
        self.output_dir = output_dir

    def make_meme(self, img_path, text, author, width=500) -> str:
        """
        Create a meme with given image, text, and author.
        Returns the path to the generated meme image.
        """

        # Load image and resize
        img = Image.open(img_path)
        ratio = width / float(img.size[0])
        height = int(ratio * float(img.size[1]))
        img = img.resize((width, height), Image.Resampling.LANCZOS)

        # Prepare text
        message = f'"{text}" - {author}'
        draw = ImageDraw.Draw(img)
        #font_path = "./_data/fonts/LilitaOne-Regular.ttf"
        font = ImageFont.load_default( size=21)

        # Random position for text
        x = random.randint(10, width - 200)
        y = random.randint(10, height - 50)
        draw.text((x, y), message, font=font, fill='white')

        # Save meme
        out_path = os.path.join(self.output_dir, f'meme_{random.randint(0,100000)}.jpg')
        os.makedirs(self.output_dir, exist_ok=True)  # <-- Ordner anlegen, falls nicht vorhanden
        img.save(out_path)
        return out_path