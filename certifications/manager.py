from django.db import models


class CertificationManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()
