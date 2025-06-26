from django.db import models

from core.models import BaseModel

class Inquiry(BaseModel):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=100)
    phone = models.BigIntegerField()
    service = models.CharField(max_length=100)
    project_detail = models.TextField()

    def __str__(self):
        return f"{self.id}: {self.email}"

    class Meta:
        db_table = "inquiries"
