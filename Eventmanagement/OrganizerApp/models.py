from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models.signals import post_save
# Create your models here.
class User(AbstractUser):
    role=models.CharField(max_length=100,default='Attendee')

    def __str__(self):
        return self.username
    
class profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name='organizer')
    profile_pic=models.ImageField(upload_to='profile_pic',null=True,blank=True,default='profile_pic/default.jpg')

def create_profile(sender,instance,created,**kwargs):
    if created and instance.role=='organizer':
        profile.objects.create(user=instance)
post_save.connect(create_profile,User)



class Event(models.Model):
    organizer = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)
    price = models.IntegerField()
    image = models.ImageField(upload_to='event_images',default='event_images/default/jpg')

    def __str__(self):
        return self.name
    
class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    description = models.CharField(max_length=150)  
    image = models.ImageField(upload_to='team',default='team/default/jpg')

    def __str__(self):
        return self.name
    
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name=models.ForeignKey(Event,on_delete=models.CASCADE)
    customer_name=models.CharField(max_length=15)
    customer_phone=models.CharField(max_length=10)
    address=models.TextField()
    booked_on=models.DateField(auto_now=True)
    booking_date=models.DateTimeField()

    is_paid = models.BooleanField(default=False)
    rzp_order_id = models.CharField(max_length=100, null=True, blank=True)



    def __str__(self):
        return self.customer_name
    