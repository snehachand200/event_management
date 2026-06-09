from OrganizerApp import views
from django.urls import path

urlpatterns = [
    path('register', views.OrganizerRegisterView.as_view(), name='organizer_view')
]