from django.contrib import admin
from .models import Movie, UserProfile, Genre, WatchHistory

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'rating', 'release_date', 'duration_minutes', 'has_poster']
    list_filter = ['genres', 'release_date', 'rating']
    search_fields = ['title', 'description']
    filter_horizontal = ['genres']
    date_hierarchy = 'release_date'
    fields = ['title', 'description', 'release_date', 'rating', 'video_url', 'duration_minutes', 'genres', 'thumbnail_url', 'poster_image']
    
    def has_poster(self, obj):
        return bool(obj.poster_image or obj.thumbnail_url)
    has_poster.boolean = True
    has_poster.short_description = 'Has Poster'

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'get_favorite_count', 'get_watchlist_count']
    filter_horizontal = ['favorite_movies', 'watchlist']
    
    def get_favorite_count(self, obj):
        return obj.favorite_movies.count()
    get_favorite_count.short_description = 'Favorites'
    
    def get_watchlist_count(self, obj):
        return obj.watchlist.count()
    get_watchlist_count.short_description = 'Watchlist'

@admin.register(WatchHistory)
class WatchHistoryAdmin(admin.ModelAdmin):
    list_display = ['user', 'movie', 'watched_at', 'progress_seconds']
    list_filter = ['watched_at', 'movie']
    search_fields = ['user__username', 'movie__title']
