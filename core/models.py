from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    email = models.EmailField(unique=True)
    avatar = models.ImageField(upload_to='avatars/')
    like_movie = models.ManyToManyField('kinofilm.Movie', related_name='movies')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']