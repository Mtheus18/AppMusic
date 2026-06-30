from django.db import models

class Song(models.Model):
    Title = models.TextField()
    Artist = models.TextField()
    Image = models.ImageField()
    audio_link = models.CharField(max_length=200, blank = True, null = True)
    audio_file = models.FileField(max_length=200, blank = True, null = True)
    duration = models.CharField(max_length=20)
    paginate = 2


    def __str__(self):
        return self.Title

