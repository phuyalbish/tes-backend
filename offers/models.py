from django.db import models
from django.utils import timezone
from utils.save_image import save_to_offer_media
from offers.manager import AllOfferManager, HiddenOfferManager, ShownOfferManager


class Offers(models.Model):
    PAGE_CHOICES = (
        ('All', 'All'),
        ('Home', 'Home'),
        ('Product', 'Product'),
        ('Training', 'Training'),
        ('Home and Product', 'Home and Product'),
        ('Home and Training', 'Home and Training'),
    )
    heading = models.CharField(max_length=100, blank=False, null=False)
    sub_heading = models.CharField(max_length=100, blank=False, null=False) 
    banner_img = models.ImageField(upload_to=save_to_offer_media, null=True, blank=True, default='/default/default_image.png')
    is_hidden = models.BooleanField(default=False)
    page = models.CharField(max_length=20, default="All", choices=PAGE_CHOICES)
    background_color = models.CharField(max_length=20, default="#FFFFFF")
    button_text = models.CharField(max_length=25, blank=False, null=False)
    button_link = models.CharField(max_length=200, blank=False, null=False)
    created_by = models.IntegerField(null=True)
    created_at = models.DateTimeField(default=timezone.now)
    modified_by = models.IntegerField(null=True)

    objects = AllOfferManager()
    hidden = HiddenOfferManager()
    shown = ShownOfferManager()

    class Meta:
        db_table = "offers"

    def __str__(self):
        return f"{self.id}: {self.name}"