from django.db import models

class Event(models.Model):
    title = models.CharField(max_length=100)
    date = models.DateField()

    def __str__(self):
        return self.title

class Participant(models.Model):
    email = models.EmailField()

    def __str__(self):
        return self.email