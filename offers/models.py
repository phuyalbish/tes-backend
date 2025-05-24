from django.db import models
from django.utils import timezone

from core.models import BaseModel
from offers.manager import (AllOfferManager, HomeOfferManager,
                            ProductOfferManager, TrainingOfferManager)
from utils.generate_random_number import generate_random_with_timestamp
from utils.save_image import save_to_offer_media


class Offers(BaseModel):
    LINK_CHOICES = (
        ("Href", "Href"),
        ("Route", "Route"),
        ("Mail", "Mail"),
    )
    heading = models.CharField(max_length=100, blank=False, null=False)
    sub_heading = models.CharField(max_length=300, blank=False, null=False)
    banner_img = models.ImageField(
        upload_to=save_to_offer_media,
        null=True,
        blank=True,
        default="/default/default_image.png",
    )
    shown_in_home_page = models.BooleanField(default=True)
    shown_in_product_page = models.BooleanField(default=False)
    shown_in_training_page = models.BooleanField(default=False)
    background_color = models.CharField(max_length=20, default="#FFFFFF")
    text_color = models.CharField(max_length=20, default="#000000")
    font_color = (models.CharField(max_length=20, default="#000000"),)
    display_id = models.BigIntegerField(default=generate_random_with_timestamp)
    link_style = models.CharField(max_length=20, default="Route", choices=LINK_CHOICES)
    button_text = models.CharField(max_length=25, blank=False, null=False)
    button_link = models.CharField(max_length=200, blank=False, null=False)
    created_by = models.IntegerField(null=True)
    deadline = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(default=timezone.now)
    modified_by = models.IntegerField(null=True)

    objects = AllOfferManager()
    home = HomeOfferManager()
    product = ProductOfferManager()
    training = TrainingOfferManager()

    class Meta:
        db_table = "offers"

    def __str__(self):
        return f"{self.id}: {self.heading}"
