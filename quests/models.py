from django.db import models

# Create your models here.
class Location(models.Model):
    name = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    
    class Meta:
        verbose_name_plural = "Locations"
        
    def __str__(self):
        return f"{self.name} ({self.region})"
    
class Quest(models.Model):
    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard')
    ]
    title = models.CharField(max_length=150)
    description = models.TextField()
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='Easy')
    reward = models.IntegerField()
    is_completed = models.BooleanField(default=False)
    location = models.ForeignKey(Location, on_delete=models.CASCADE, related_name='quests')
    
    def __str__(self):
        return self.title