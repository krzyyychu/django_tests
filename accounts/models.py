from django.db import models
from django.contrib.auth.models import User

class Ballot(models.Model):
    display_name = models.CharField((""), max_length=50)
    assigned_person = models.CharField((""), max_length=50)
    username = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return "NAME: "+self.display_name+", ASSIGNED: "+self.assigned_person
