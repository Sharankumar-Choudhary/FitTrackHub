from django.contrib import admin
from .models import User, StudioBranch, FitnessClass, Reservation


admin.site.register(User)
admin.site.register(StudioBranch)
admin.site.register(FitnessClass)
admin.site.register(Reservation)