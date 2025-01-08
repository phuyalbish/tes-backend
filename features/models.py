from django.db import models
from django.utils import timezone

# Create your models here.
class Features(models.Model):
    name = models.CharField(max_length=100, blank=False, null=False)
    description = models.TextField(blank=False, null=False)

    created_by = models.IntegerField(null=True)
    created_at = models.DateTimeField(default=timezone.now)
    modified_by = models.IntegerField(null=True)

    class Meta:
        db_table = "features"

    def __str__(self):
        return f"{self.id}: {self.name}"