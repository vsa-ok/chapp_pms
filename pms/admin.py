from django.contrib import admin
from .models import Room, Booking, Customer, Room_type
from .forms import BookingDatesForm

class BookingAdmin(admin.ModelAdmin):
    form = BookingDatesForm

admin.site.register(Booking, BookingAdmin)
admin.site.register([Room, Customer, Room_type])
