from django.contrib import admin
from library.models import Song

@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    pass

