from django.db import models


class book(models.Model):
    author=models.CharField(max_length=50)
    title=models.CharField(max_length=50)
    page=models.IntegerField()
    price=models.FloatField()
 