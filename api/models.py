from django.db import models


class Asset(models.Model): # to define a simple Asset model with a name and description field. This model will be used to demonstrate the CRUD operations in our API.
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
