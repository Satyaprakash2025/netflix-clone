from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from streaming.models import Movie
from PIL import Image, ImageDraw, ImageFont
import io
import os

class Command(BaseCommand):
    help = 'Create local poster images for movies'

    def handle(self, *args, **options):
        # Movie titles and colors
        movies_data = {
            'Stranger Things': '#FF0000',
            'The Crown': '#FFD700', 
            'Breaking Bad: El Camino': '#00FF00',
            'The Witcher': '#800080',
            'Money Heist': '#FF4500',
            'Dark': '#000000',
            'Ozark': '#008080',
            'Narcos': '#DAA520',
            'House of Cards': '#DC143C',
            'The Queen\'s Gambit': '#9400D3'
        }
        
        for movie in Movie.objects.all():
            if movie.title in movies_data and not movie.poster_image:
                try:
                    # Create a simple poster image
                    width, height = 300, 450
                    color = movies_data[movie.title]
                    
                    # Create image
                    img = Image.new('RGB', (width, height), color=color)
                    draw = ImageDraw.Draw(img)
                    
                    # Add movie title text
                    try:
                        # Use default font
                        font = ImageFont.load_default()
                    except:
                        font = None
                    
                    # Calculate text position
                    text = movie.title
                    if font:
                        text_bbox = draw.textbbox((0, 0), text, font=font)
                        text_width = text_bbox[2] - text_bbox[0]
                        text_height = text_bbox[3] - text_bbox[1]
                    else:
                        text_width = len(text) * 6  # rough estimate
                        text_height = 11
                    
                    x = (width - text_width) // 2
                    y = (height - text_height) // 2
                    
                    # Choose text color based on background
                    text_color = '#FFFFFF' if color != '#FFD700' else '#000000'
                    
                    # Draw text
                    draw.text((x, y), text, fill=text_color, font=font)
                    
                    # Save to BytesIO
                    img_io = io.BytesIO()
                    img.save(img_io, format='PNG')
                    img_io.seek(0)
                    
                    # Create filename
                    filename = f"{movie.title.replace(' ', '_').replace(':', '').lower()}.png"
                    
                    # Save to model
                    movie.poster_image.save(
                        filename,
                        ContentFile(img_io.getvalue()),
                        save=True
                    )
                    
                    self.stdout.write(
                        self.style.SUCCESS(f'Created poster for: {movie.title}')
                    )
                    
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f'Error creating poster for {movie.title}: {str(e)}')
                    )
            elif movie.poster_image:
                self.stdout.write(
                    self.style.WARNING(f'Poster already exists for: {movie.title}')
                )
        
        self.stdout.write(
            self.style.SUCCESS('Local poster creation completed!')
        )