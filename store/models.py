from django.db import models
from django.contrib.auth.models import User
class Marksheet(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    math = models.IntegerField()
    science = models.IntegerField()
    english = models.IntegerField()
    computer = models.IntegerField()
    total = models.IntegerField(blank=True)
    percentage = models.FloatField(blank=True)
    def save(self, *args, **kwargs):
        self.total = self.math + self.science + self.english + self.computer
        self.percentage = self.total / 4
        super().save(*args, **kwargs)
    def __str__(self):
        return self.user.username