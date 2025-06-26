from django.db import models
from core.models import BaseModel
from cloudinary.uploader import destroy
from core.mixins import CloudinaryImageProcessingMixin

class SlideImage(CloudinaryImageProcessingMixin, BaseModel):
    priority = models.IntegerField(blank=False, null=False)
    class Meta:
        db_table = "slide_image"
        ordering = ['priority']

    def __str__(self):
        return f"{self.priority}"

    def delete(self, *args, **kwargs):
        if self.image:
            destroy(self.image.public_id)
        super().delete(*args, **kwargs)


class SlideProductImage(CloudinaryImageProcessingMixin, BaseModel):
    priority = models.IntegerField(blank=False, null=False)
    class Meta:
        db_table = "slide_product_image"
        ordering = ['priority']

    def __str__(self):
        return f"{self.priority}"

    def delete(self, *args, **kwargs):
        if self.image:
            destroy(self.image.public_id)
        super().delete(*args, **kwargs)

class Features(BaseModel):
    name = models.CharField(max_length=100, blank=False, null=False)
    description = models.TextField(blank=False, null=False)

    class Meta:
        db_table = "features"

    def __str__(self):
        return f"{self.id}: {self.name}"
