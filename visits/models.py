from django.db import models

class Visit(models.Model):
    count = models.PositiveIntegerField(default=0)

    def increment(self):
        self.count += 1
        self.save()
