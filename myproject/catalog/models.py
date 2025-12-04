from django.db import models

class Movie(models.Model):
    title = models.CharField (max_length = 255)
    director = models.CharField(max_length = 100)
    release_year =models.IntegerField()
    synopsis = models.TextField(blank=True)
    rating = models.DecimalField(max_digits = 3,decimal_places = 1)
    
    def __str__(self):
        return self.title


# Create your models here.
