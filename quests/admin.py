from django.contrib import admin
from .models import Location, Quest
# Register your models here.

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'region')
    search_fields = ('name', 'region')
    
@admin.register(Quest)
class QuestAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'difficulty', 'reward', 'is_completed')
    list_filter = ('is_completed', 'difficulty', 'location')
    search_fields = ('title', 'description')
