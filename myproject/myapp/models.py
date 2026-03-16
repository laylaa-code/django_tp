from django.db import models


class Feature(models.Model):

    name = models.CharField(max_length=100)

    details = models.TextField()

    def __str__(self):

        return self.name