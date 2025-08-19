from django.urls import path
from . import views


app_name = 'movies'

urlpatterns = [
    path("", views.index, name="index"),
    path("genre/<int:genre_id>/", views.index, name="index_by_genre"),
    path("movie/<int:pk>/", views.movie_detail, name="movie_detail"),
]