from django.shortcuts import render
from .models import Movie

def home(request):
    movies = Movie.objects.all()
    return render(request, 'kinofilm/home.html', {'movies':movies})


def detail_film(request, film_id):
    film = Movie.objects.get(id=film_id)
    return render(request, 'kinofilm/detail_film.html', {'film':film})


