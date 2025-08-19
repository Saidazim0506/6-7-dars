from django.shortcuts import render, get_object_or_404
from .models import Genre, Movie


# Create your views here.
def index(request, genre_id=None):
    genres = Genre.object.all()
    movies = Movie.object.all()
    active_genre = None

    if genre_id():
        active_genre = get_object_or_404(Genre, id=genre_id)
        movies = movies.filter(genre=active_genre)

    context = {
        "genres": genres,
        "movies": movies,
        "active_genre": active_genre
    }

    return render(request, "movies/index.html", context)

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, "movies/detail.html", {"movie", movie})
