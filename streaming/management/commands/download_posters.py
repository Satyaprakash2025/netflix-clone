from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from streaming.models import Movie
import requests
import os

class Command(BaseCommand):
    help = 'Download poster images for movies'

    def handle(self, *args, **options):
        # Simple placeholder posters that will definitely work
        poster_urls = {
            'Stranger Things': 'https://via.placeholder.com/300x450/FF0000/FFFFFF?text=Stranger+Things',
            'The Crown': 'https://via.placeholder.com/300x450/FFD700/000000?text=The+Crown',
            'Breaking Bad: El Camino': 'https://via.placeholder.com/300x450/00FF00/000000?text=El+Camino',
            'The Witcher': 'https://via.placeholder.com/300x450/800080/FFFFFF?text=The+Witcher',
            'Money Heist': 'https://via.placeholder.com/300x450/FF4500/FFFFFF?text=Money+Heist',
            'Dark': 'https://via.placeholder.com/300x450/000000/FFFFFF?text=Dark',
            'Ozark': 'https://via.placeholder.com/300x450/008080/FFFFFF?text=Ozark',
            'Narcos': 'https://via.placeholder.com/300x450/DAA520/000000?text=Narcos',
            'House of Cards': 'https://via.placeholder.com/300x450/DC143C/FFFFFF?text=House+of+Cards',
            'The Queen\'s Gambit': 'https://via.placeholder.com/300x450/9400D3/FFFFFF?text=Queens+Gambit'
        }
        
        for movie in Movie.objects.all():
            if movie.title in poster_urls and not movie.poster_image:
                try:
                    url = poster_urls[movie.title]
                    response = requests.get(url)
                    
                    if response.status_code == 200:
                        # Create filename
                        filename = f"{movie.title.replace(' ', '_').replace(':', '').lower()}.png"
                        
                        # Save image
                        movie.poster_image.save(
                            filename,
                            ContentFile(response.content),
                            save=True
                        )
                        
                        self.stdout.write(
                            self.style.SUCCESS(f'Downloaded poster for: {movie.title}')
                        )
                    else:
                        self.stdout.write(
                            self.style.ERROR(f'Failed to download poster for: {movie.title}')
                        )
                        
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f'Error downloading poster for {movie.title}: {str(e)}')
                    )
            elif movie.poster_image:
                self.stdout.write(
                    self.style.WARNING(f'Poster already exists for: {movie.title}')
                )
        
        self.stdout.write(
            self.style.SUCCESS('Poster download process completed!')
        )