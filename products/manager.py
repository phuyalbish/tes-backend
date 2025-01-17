from django.db import models


class CategoryManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()
    

class BrandManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()

class AllProductManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()


class HiddenProductManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_hidden=True)
    

class ShownProductManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_hidden=False)
