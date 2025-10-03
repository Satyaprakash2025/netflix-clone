from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login,logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from .models import Movie, UserProfile, Genre, WatchHistory
from .forms import RegistrationForm, LoginForm

def home(request):
    if request.user.is_authenticated:
        # Get search query
        search_query = request.GET.get('search', '')
        genre_filter = request.GET.get('genre', '')
        
        # Start with all movies
        movies = Movie.objects.all()
        
        # Apply search filter
        if search_query:
            movies = movies.filter(
                Q(title__icontains=search_query) | 
                Q(description__icontains=search_query)
            )
        
        # Apply genre filter
        if genre_filter:
            movies = movies.filter(genres__name=genre_filter)
        
        # Get all genres for filter dropdown
        genres = Genre.objects.all()
        
        # Get user's favorites and watchlist for highlighting
        user_profile, created = UserProfile.objects.get_or_create(user=request.user)
        favorite_movie_ids = user_profile.favorite_movies.values_list('id', flat=True)
        watchlist_movie_ids = user_profile.watchlist.values_list('id', flat=True)
        
        context = {
            'movies': movies,
            'genres': genres,
            'search_query': search_query,
            'selected_genre': genre_filter,
            'favorite_movie_ids': list(favorite_movie_ids),
            'watchlist_movie_ids': list(watchlist_movie_ids),
        }
        return render(request,'streaming/home.html', context)
    return redirect('login')

@login_required
def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    
    # Record watch history
    WatchHistory.objects.update_or_create(
        user=request.user,
        movie=movie,
        defaults={'progress_seconds': 0}
    )
    
    # Get user profile for favorites/watchlist status
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    is_favorite = user_profile.favorite_movies.filter(id=movie_id).exists()
    is_in_watchlist = user_profile.watchlist.filter(id=movie_id).exists()
    
    context = {
        'movie': movie,
        'is_favorite': is_favorite,
        'is_in_watchlist': is_in_watchlist,
    }
    return render(request,'streaming/movie_detail.html', context)

@login_required
def toggle_favorite(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if user_profile.favorite_movies.filter(id=movie_id).exists():
        user_profile.favorite_movies.remove(movie)
        is_favorite = False
        message = f"Removed {movie.title} from favorites"
    else:
        user_profile.favorite_movies.add(movie)
        is_favorite = True
        message = f"Added {movie.title} to favorites"
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'is_favorite': is_favorite, 'message': message})
    
    messages.success(request, message)
    return redirect('movie_detail', movie_id=movie_id)

@login_required
def toggle_watchlist(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if user_profile.watchlist.filter(id=movie_id).exists():
        user_profile.watchlist.remove(movie)
        is_in_watchlist = False
        message = f"Removed {movie.title} from watchlist"
    else:
        user_profile.watchlist.add(movie)
        is_in_watchlist = True
        message = f"Added {movie.title} to watchlist"
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'is_in_watchlist': is_in_watchlist, 'message': message})
    
    messages.success(request, message)
    return redirect('movie_detail', movie_id=movie_id)

@login_required
def my_favorites(request):
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    favorite_movies = user_profile.favorite_movies.all()
    return render(request, 'streaming/my_favorites.html', {'movies': favorite_movies})

@login_required
def my_watchlist(request):
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    watchlist_movies = user_profile.watchlist.all()
    return render(request, 'streaming/my_watchlist.html', {'movies': watchlist_movies})

@login_required
def watch_history(request):
    history = WatchHistory.objects.filter(user=request.user).select_related('movie')
    return render(request, 'streaming/watch_history.html', {'history': history})

def register(request):
    if request.method =='POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            messages.success(request, 'Registration successful! You can now log in.')
            return redirect('login')
    else:
        form = RegistrationForm()
    return render(request,'streaming/register.html',{'form':form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        
    else:
        form = LoginForm()
    return render(request,'streaming/login.html',{'form':form})

def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')
