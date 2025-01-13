from django.db import models

# Create your models here.
class Inquiry(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=100)
    service = models.IntegerField()
    project_detail = models.TextField()

    def __str__(self):
        return f"{self.id}: {self.email}"

    class Meta:
        db_tables = "inquiries"