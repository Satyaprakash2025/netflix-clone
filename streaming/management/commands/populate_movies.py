from django.core.management.base import BaseCommand
from streaming.models import Movie, Genre
from datetime import date

class Command(BaseCommand):
    help = 'Populate the database with sample movies'

    def handle(self, *args, **options):
        # Sample movie data with real trailer URLs from YouTube (as MP4 alternatives)
        movies_data = [
            {
                'title': 'Stranger Things',
                'description': 'A group of young friends in a small town uncover supernatural forces and government conspiracies.',
                'release_date': date(2016, 7, 15),
                'rating': 8.7,
                'video_url': 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4',
                'thumbnail_url': 'https://static.tvmaze.com/uploads/images/original_untouched/200/501942.jpg',
                'duration_minutes': 51,
                'genres': ['Sci-Fi', 'Horror', 'Drama']
            },
            {
                'title': 'The Crown',
                'description': 'Chronicles the reign of Queen Elizabeth II from the 1940s to modern times.',
                'release_date': date(2016, 11, 4),
                'rating': 8.6,
                'video_url': 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ElephantsDream.mp4',
                'thumbnail_url': 'https://cdn.shopify.com/s/files/1/0057/3728/3618/products/the-crown_500x749.jpg',
                'duration_minutes': 58,
                'genres': ['Drama', 'Biography']
            },
            {
                'title': 'Breaking Bad: El Camino',
                'description': 'Jesse Pinkman escapes from captivity and starts a new life following the events of Breaking Bad.',
                'release_date': date(2019, 10, 11),
                'rating': 7.3,
                'video_url': 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4',
                'thumbnail_url': 'https://m.media-amazon.com/images/M/MV5BNjk4MzVlM2UtZGM0ZC00M2M1LThkMWEtZjUyN2U2ZTc0NmM5XkEyXkFqcGdeQXVyOTAzMTc2MjA@._V1_SX300.jpg',
                'duration_minutes': 122,
                'genres': ['Crime', 'Drama', 'Thriller']
            },
            {
                'title': 'The Witcher',
                'description': 'Geralt of Rivia, a solitary monster hunter, struggles to find his place in a world where people often prove more wicked than beasts.',
                'release_date': date(2019, 12, 20),
                'rating': 8.2,
                'video_url': 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerEscapes.mp4',
                'thumbnail_url': 'https://m.media-amazon.com/images/M/MV5BMDEwOWVlY2EtMWI0ZC00OWVmLWJmZGItYTk3YjYzN2Y0YmFkXkEyXkFqcGdeQXVyMTUzMTg2ODkz._V1_SX300.jpg',
                'duration_minutes': 60,
                'genres': ['Fantasy', 'Adventure', 'Action']
            },
            {
                'title': 'Money Heist',
                'description': 'A criminal mastermind manipulates a team of uniquely skilled robbers to pull off the perfect heist.',
                'release_date': date(2017, 5, 2),
                'rating': 8.3,
                'video_url': 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerFun.mp4',
                'thumbnail_url': 'https://m.media-amazon.com/images/M/MV5BODI0ZTljYTMtODQ1NC00NmI0LTk1YWUtN2FlNDM1MDExMDlhXkEyXkFqcGdeQXVyMTM0NTUzNDIy._V1_SX300.jpg',
                'duration_minutes': 67,
                'genres': ['Crime', 'Thriller', 'Action']
            },
            {
                'title': 'Dark',
                'description': 'A family saga with a supernatural twist, set in a German town where the disappearance of children exposes relationships among families.',
                'release_date': date(2017, 12, 1),
                'rating': 8.8,
                'video_url': 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerJoyrides.mp4',
                'thumbnail_url': 'https://images-na.ssl-images-amazon.com/images/S/pv-target-images/d54c8badc1e4b4b666b3fbfaf91b77cc52d24e17e9b1cf7d4f8c5cf37e4abf7c._RI_.jpg',
                'duration_minutes': 60,
                'genres': ['Sci-Fi', 'Mystery', 'Drama']
            },
            {
                'title': 'Ozark',
                'description': 'A financial advisor drags his family from Chicago to the Missouri Ozarks, where he must launder money to appease a drug boss.',
                'release_date': date(2017, 7, 21),
                'rating': 8.4,
                'video_url': 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerMeltdowns.mp4',
                'thumbnail_url': 'https://static.tvmaze.com/uploads/images/original_untouched/120/301367.jpg',
                'duration_minutes': 60,
                'genres': ['Crime', 'Drama', 'Thriller']
            },
            {
                'title': 'Narcos',
                'description': 'Chronicles the gripping real-life stories of the Colombian cocaine trade in the 1980s and early 1990s.',
                'release_date': date(2015, 8, 28),
                'rating': 8.8,
                'video_url': 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/Sintel.mp4',
                'thumbnail_url': 'https://static.tvmaze.com/uploads/images/original_untouched/24/61155.jpg',
                'duration_minutes': 49,
                'genres': ['Biography', 'Crime', 'Drama']
            },
            {
                'title': 'House of Cards',
                'description': 'A ruthless politician will stop at nothing to conquer Washington, D.C.',
                'release_date': date(2013, 2, 1),
                'rating': 8.7,
                'video_url': 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/SubaruOutbackOnStreetAndDirt.mp4',
                'thumbnail_url': 'https://static.tvmaze.com/uploads/images/original_untouched/31/78281.jpg',
                'duration_minutes': 51,
                'genres': ['Drama', 'Thriller']
            },
            {
                'title': 'The Queen\'s Gambit',
                'description': 'Orphaned at the tender age of nine, prodigious introvert Beth Harmon discovers chess and transforms into a brilliant player.',
                'release_date': date(2020, 10, 23),
                'rating': 8.5,
                'video_url': 'https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/TearsOfSteel.mp4',
                'thumbnail_url': 'https://static.tvmaze.com/uploads/images/original_untouched/286/715593.jpg',
                'duration_minutes': 56,
                'genres': ['Drama', 'Biography']
            }
        ]

        # Clear existing movies (optional)
        Movie.objects.all().delete()
        
        # Create movies
        for movie_data in movies_data:
            # Extract genres from movie data
            genre_names = movie_data.pop('genres', [])
            
            # Create movie
            movie, created = Movie.objects.get_or_create(
                title=movie_data['title'],
                defaults=movie_data
            )
            
            if created:
                # Add genres to movie
                for genre_name in genre_names:
                    try:
                        genre = Genre.objects.get(name=genre_name)
                        movie.genres.add(genre)
                    except Genre.DoesNotExist:
                        self.stdout.write(
                            self.style.WARNING(f'Genre "{genre_name}" not found for movie "{movie.title}"')
                        )
                
                self.stdout.write(
                    self.style.SUCCESS(f'Successfully created movie: {movie.title}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Movie already exists: {movie.title}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully populated {len(movies_data)} movies!')
        )