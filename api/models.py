from django.db import models

class User(models.Model):
    id = models.AutoField(primary_key=True)  # Auto-increment unique ID
    email = models.EmailField(unique=True)   # Validates email + unique
    password = models.CharField(max_length=255)  # Store hashed password later

    def __str__(self):
        return self.email
