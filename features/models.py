from django.db import models
from django.utils import timezone

from core.models import BaseModel
from utils.save_image import save_to_basic_media, save_to_product_slide_media


class SlideImage(BaseModel):
    main_img = models.ImageField(
        upload_to=save_to_basic_media,
        null=True,
        blank=True,
        default="/default/default_slide_image.png",
    )
    link = models.CharField(max_length=300, blank=True, null=True)

    class Meta:
        db_table = "slide_image"

    def __str__(self):
        return f"{self.id}"


class SlideProductImage(BaseModel):
    main_img = models.ImageField(
        upload_to=save_to_product_slide_media,
        null=True,
        blank=True,
        default="/default/default_slide_image.png",
    )

    class Meta:
        db_table = "slide_product_image"

    def __str__(self):
        return f"{self.id}"

  
class Features(BaseModel):
    name = models.CharField(max_length=100, blank=False, null=False)
    description = models.TextField(blank=False, null=False)

    class Meta:
        db_table = "features"

    def __str__(self):
        return f"{self.id}: {self.name}"
