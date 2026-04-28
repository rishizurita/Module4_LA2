from django.db import models
from django.contrib.auth.models import User
from .encryption import encrypt_data

def save(self, *args, **kwargs):
    if self.card_number and isinstance(self.card_number, str):
        self.card_number = encrypt_data(self.card_number)
    super().save(*args, **kwargs)

class StudentRecord(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)
    year_level = models.IntegerField()

    # encrypted field
    card_number = models.BinaryField(null=True, blank=True)

    def __str__(self):
        return self.full_name