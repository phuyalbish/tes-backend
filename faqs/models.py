from django.db import models

from core.models import BaseModel

class FAQ(BaseModel):
    question = models.TextField(blank=False, null=False)
    description = models.TextField(blank=False, null=False)

    def __str__(self):
        return f"{self.id}: {self.question}"

    class Meta:
        db_table = "faqs"
