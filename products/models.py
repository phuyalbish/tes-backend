from django.db import models
from django.utils import timezone
from django.utils.text import slugify

from core.models import BaseModel
from products.manager import (AllProductManager, BrandManager, CategoryManager,
                              HiddenProductManager, ShownProductManager)
from utils.save_image import (save_to_brand_media, save_to_category_media,
                              save_to_product_media)


class Categories(BaseModel):
    name = models.CharField(max_length=100, blank=False, null=False)
    back_img = models.ImageField(
        upload_to=save_to_category_media,
        null=True,
        blank=True,
        default="/default/default_image.png",
    )

    objects = CategoryManager()

    class Meta:
        db_table = "categories"

    def __str__(self):
        return f"{self.id}: {self.name}"


class Brands(BaseModel):
    name = models.CharField(max_length=100, blank=False, null=False)
    main_img = models.ImageField(
        upload_to=save_to_brand_media,
        null=True,
        blank=True,
        default="/default/default_image.png",
    )

    objects = BrandManager()

    class Meta:
        db_table = "product_brand"

    def __str__(self):
        return f"{self.id}: {self.name}"


class Products(BaseModel):
    STATUS_CHOICES = (
        ("Out of Stock", "Out of Stock"),
        ("Available", "Available"),
        ("Limited", "Limited"),
    )
    name = models.CharField(max_length=100, blank=False, null=False)
    slug = models.SlugField(unique=True, null=False, blank=True)
    price = models.IntegerField(blank=False, null=False)
    brand = models.ForeignKey(
        Brands, on_delete=models.SET_NULL, null=True, related_name="product_brands"
    )
    discount_percent = models.IntegerField(blank=False, default=0, null=False)
    stock = models.IntegerField(default=1)
    description = models.CharField(max_length=500, blank=False, null=False)
    sales = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    category = models.ForeignKey(
        Categories,
        on_delete=models.SET_NULL,
        null=True,
        related_name="product_categories",
    )
    main_img = models.ImageField(
        upload_to=save_to_product_media,
        null=True,
        blank=True,
        default="/default/default_image.png",
    )
    is_hidden = models.BooleanField(default=False)
    created_by = models.IntegerField(null=True)
    created_at = models.DateTimeField(default=timezone.now)
    modified_by = models.IntegerField(null=True)

    objects = AllProductManager()
    hidden = HiddenProductManager()
    shown = ShownProductManager()

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    class Meta:
        db_table = "products"

    def __str__(self):
        return f"{self.id}: {self.name}"


class ProductSpecifications(BaseModel):
    product = models.ForeignKey(
        Products, on_delete=models.CASCADE, related_name="product_specifications"
    )
    heading = models.CharField(max_length=100, blank=False, null=False)
    value = models.CharField(max_length=300, blank=False, null=False)

    class Meta:
        db_table = "product_specifications"

    def __str__(self):
        return f"{self.id}: {self.heading} for {self.product}"


class ProductImages(BaseModel):
    product = models.ForeignKey(
        Products, on_delete=models.CASCADE, related_name="product_images"
    )
    caption = models.CharField(max_length=200, blank=False, null=False)
    img = models.ImageField(
        upload_to=save_to_product_media,
        null=True,
        blank=True,
        default="/default/default_image.png",
    )

    class Meta:
        db_table = "product_images"

    def __str__(self):
        return f"{self.id}: {self.product}"
