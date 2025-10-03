from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name='home'),
    path('movie/<int:movie_id>/',views.movie_detail, name='movie_detail'),
    path('register/',views.register,name='register'),
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('toggle-favorite/<int:movie_id>/', views.toggle_favorite, name='toggle_favorite'),
    path('toggle-watchlist/<int:movie_id>/', views.toggle_watchlist, name='toggle_watchlist'),
    path('my-favorites/', views.my_favorites, name='my_favorites'),
    path('my-watchlist/', views.my_watchlist, name='my_watchlist'),
    path('watch-history/', views.watch_history, name='watch_history'),
]