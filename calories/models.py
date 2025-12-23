from django.db import models

# Create your models here.
class foodItems(models.Model):
    food_name = models.CharField(max_length=100)
    calorie_count = models.IntegerField()

    def __str__(self):
        return self.food_name
    
