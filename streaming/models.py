from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    release_date = models.DateField()
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    video_url = models.URLField() # URL of the video file or stream
    genres = models.ManyToManyField(Genre, blank=True)
    duration_minutes = models.PositiveIntegerField(default=120)
    thumbnail_url = models.URLField(blank=True, null=True)
    poster_image = models.ImageField(upload_to='posters/', blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.title
    
    @property
    def get_poster_url(self):
        """Return poster image URL if available, otherwise thumbnail_url"""
        if self.poster_image:
            return self.poster_image.url
        return self.thumbnail_url
    
    class Meta:
        ordering = ['-created_at']

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    favorite_movies = models.ManyToManyField(Movie, blank=True, related_name='favorited_by')
    watchlist = models.ManyToManyField(Movie, blank=True, related_name='in_watchlist')
    
    def __str__(self):
        return f"{self.user.username}'s profile"

class WatchHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    watched_at = models.DateTimeField(auto_now_add=True)
    progress_seconds = models.PositiveIntegerField(default=0)  # Track viewing progress
    
    class Meta:
        unique_together = ['user', 'movie']
        ordering = ['-watched_at']
    
    def __str__(self):
        return f"{self.user.username} watched {self.movie.title}"
