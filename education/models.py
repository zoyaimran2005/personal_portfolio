from django.db import models

class Education(models.Model):

    institute = models.CharField(max_length=200)

    degree = models.CharField(max_length=200)

    final_grade = models.CharField(max_length=100)

    duration = models.CharField(max_length=100)

    def __str__(self):
        return self.degree