from AttendeeApp import views
from django.urls import path

urlpatterns = [
        path('', views.HomeView.as_view(), name='home_view'),
        path('about',views.AboutView.as_view(),name='about_view'),
        path('attendee/register',views.AttenteeRegister.as_view(),name='attenttee_register'),
        path('attendee/login',views.AttentteeLogin.as_view(),name='attenttee_login'),
        path('attendee/logout',views.Logout.as_view(),name='attendee_logout'),
        path('EventView',views.EventView.as_view(),name='event_View'),
        path('EventdetailsView/<int:id>/',views.EventdetailsView.as_view(),name='eventdetailsView'),
        path('BookingView/<int:id>/',views.BookingView.as_view(),name='booking_view'),
        path('BookingdetailsView',views.BookingdetailsView.as_view(),name='booking_details_view'),
        path('BookingdeleteView/<int:id>/',views.BookingDeleteView.as_view(),name='booking_delete_view'),
        path('payment-confirmation/', views.PaymentConfirmation.as_view(), name='payment_confirmation'),
        
]



