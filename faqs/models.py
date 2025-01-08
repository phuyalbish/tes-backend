from django.db import models
from django.utils import timezone
# Create your models here.
class FAQ(models.Model):
    question = models.TextField(blank=False, null=False)
    description = models.TextField(blank=False, null=False)

    created_by = models.IntegerField(null=True)
    created_at = models.DateTimeField(default=timezone.now)
    modified_by = models.IntegerField(null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.id}: {self.question}"

    class Meta:
        db_table = "faqs"

