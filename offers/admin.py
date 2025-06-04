from django.contrib import admin
from offers.models import Offers
from offers.forms import OfferForm

@admin.register(Offers)
class OffersAdmin(admin.ModelAdmin):
    form = OfferForm