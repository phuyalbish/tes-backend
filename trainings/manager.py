from django.db import models

class AllTrainingManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()


class HiddenTrainingManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_hidden=True)
    

class ShownTrainingManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_hidden=False)
