from django.core.management.base import BaseCommand
from streaming.models import Genre

class Command(BaseCommand):
    help = 'Populate the database with movie genres'

    def handle(self, *args, **options):
        genres_data = [
            {'name': 'Action', 'description': 'High-energy movies with exciting sequences'},
            {'name': 'Drama', 'description': 'Character-driven stories with emotional depth'},
            {'name': 'Comedy', 'description': 'Light-hearted movies designed to entertain'},
            {'name': 'Thriller', 'description': 'Suspenseful movies that keep you on edge'},
            {'name': 'Sci-Fi', 'description': 'Science fiction and futuristic stories'},
            {'name': 'Horror', 'description': 'Scary movies designed to frighten'},
            {'name': 'Romance', 'description': 'Love stories and romantic relationships'},
            {'name': 'Adventure', 'description': 'Exciting journeys and quests'},
            {'name': 'Crime', 'description': 'Stories involving criminal activities'},
            {'name': 'Fantasy', 'description': 'Magical and supernatural stories'},
            {'name': 'Mystery', 'description': 'Puzzles and unknown elements to solve'},
            {'name': 'Biography', 'description': 'Life stories of real people'},
        ]

        for genre_data in genres_data:
            genre, created = Genre.objects.get_or_create(
                name=genre_data['name'],
                defaults={'description': genre_data['description']}
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Successfully created genre: {genre.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Genre already exists: {genre.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully populated {len(genres_data)} genres!')
        )