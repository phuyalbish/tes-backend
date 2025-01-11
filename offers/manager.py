from django.db import models

class AllOfferManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()


class TrainingOfferManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(shown_in_training_page=True)
    

class HomeOfferManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(shown_in_home_page=True)
    

class ProductOfferManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(shown_in_product_page=True)
    
