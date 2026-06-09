from django.contrib import admin
from OrganizerApp.models import Event,Booking,TeamMember
# Register your models here.

admin.site.register(Event)

class EventAdmin(admin.ModelAdmin):
    exclude=['organizer']
    def save_model(self, request, obj, form, change):
        if not change:
            obj.organizer=request.user
        return super().save_model(request, obj, form, change)

admin.site.register(Booking)
admin.site.register(TeamMember)