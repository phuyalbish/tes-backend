from django.db import models

class VisitCount(models.Model):
    count = models.IntegerField(default=0)

    def __str__(self):
        return f"Visits: {self.count}"

    @classmethod
    def increment(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        obj.count += 1
        obj.save()

    @classmethod
    def get_count(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj.count