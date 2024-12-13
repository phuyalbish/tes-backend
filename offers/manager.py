from django.db import models

class AllOfferManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()


class HiddenOfferManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_hidden=True)
    

class ShownOfferManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_hidden=False)
