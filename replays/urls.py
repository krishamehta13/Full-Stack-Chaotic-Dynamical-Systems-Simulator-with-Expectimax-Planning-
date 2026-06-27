from django.urls import path
from . import views

urlpatterns = [
    path('api/replays/', views.save_replay, name='save_replay'),
    path('api/leaderboard/', views.get_leaderboard, name='get_leaderboard'),
    path('api/replays/<int:pk>/', views.get_replay, name='get_replay'),
]
