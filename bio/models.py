from django.db import models

class Bio(models.Model):

    name = models.CharField(max_length=100)

    designation = models.CharField(max_length=100)

    age = models.IntegerField()

    intro = models.TextField()

    email = models.EmailField()

    profile_picture = models.ImageField(upload_to='profile_pictures/')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name