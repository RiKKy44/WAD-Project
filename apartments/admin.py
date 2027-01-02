from django.contrib import admin
from .models import Category, Amenity, Apartment, Reservation


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "description"]


@admin.register(Amenity)
class AmenityAdmin(admin.ModelAdmin):
    list_display = ["name"]


@admin.register(Apartment)
class ApartmentAdmin(admin.ModelAdmin):
    list_display = ["title", "city", "monthly_price", "category", "owner"]
    list_filter = ["category", "city"]
    search_fields = ["title", "city"]
    filter_horizontal = ["amenities"]


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ["apartment", "tenant", "start_date", "end_date", "status"]
    list_filter = ["status"]
    search_fields = ["apartment__title", "tenant__username"]
