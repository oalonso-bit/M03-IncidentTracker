from django.db import models

class SecurityIncident(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    severity = models.CharField(max_length=50)
    detected_at = models.DateTimeField()

    def __str__(self):
        return self.title
