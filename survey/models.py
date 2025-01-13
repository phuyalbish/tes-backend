from django.db import models

# Create your models here.

class SurveyManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)


class SurveyDeletedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=True)

class Survey(models.Model):
    name = models.CharField(max_length=100)
    count = models.IntegerField(default=0)
    is_deleted = models.BooleanField(default=False)

    objects = SurveyManager()
    deleted = SurveyDeletedManager()

    class Meta:
        db_table = "surveys"

    def __str__(self):
        return f"{self.id}: {self.name}"