from django.shortcuts import render,redirect
from django.views import View
from OrganizerApp.models import Event,TeamMember,Booking
from OrganizerApp.forms import UserRegisterForm
from django.contrib.auth import authenticate,login,logout
from django.utils.decorators import method_decorator
from django.utils.decorators import method_decorator
from OrganizerApp.forms import BookingCreateForm
from django.contrib import messages
import razorpay
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse

# Create your views here.

RZP_API_KEY="rzp_test_SfPC3awhCxyBaZ"
RZP_KEY_SECRET='lWEdoiLzsMFNQS7qXzLviuEH'


def login_required(fn):
    def wrapper(request,*args,**kwargs):
        if not request.user.is_authenticated:
            return redirect('attenttee_login')
        else:
            return fn(request,*args,**kwargs)        
    return wrapper
    

class HomeView(View):
    def get(self,request,*args,**kwargs):
        events=Event.objects.all()
        return render(request,'index.html',{'events':events})
    
class AboutView(View):
    def get(self,request):
        teams=TeamMember.objects.all()
        return render(request,'about.html',{'teams':teams})
    
class AttenteeRegister(View):
    def get(self,request,*args,**kwargs):
        form=UserRegisterForm()
        return render(request,'user_register.html',{'form':form})
    
    def post(self,request,*args,**kwargs):
        form=UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('attenttee_login')
        
class AttentteeLogin(View):
    def get(self,request,*args,**kwargs):
        form=UserRegisterForm()
        return render(request,'user_register.html',{'form':form})
    
    def post(self,request,*args,**kwargs):
        username=request.POST.get('username')
        psw=request.POST.get('password')
        res=authenticate(request,username=username,password=psw)
        if res:
            login(request,res)
            if res.role=='Attendee':
                return redirect('home_view')
            
class Logout(View):
    def get(self,request):
        logout(request)
        return redirect('attenttee_login')
            
class EventView(View):
    def get(self,request,*args,**kwargs):
        events=Event.objects.all()
        return render(request,'event.html',{'events':events})
    
class EventdetailsView(View):
    def get(self,request,*args,**kwargs):
        eventdetail_id=kwargs.get('id')
        eventdetail=Event.objects.get(id=eventdetail_id)
        return render(request,'event-details.html',{'eventdetail':eventdetail})

@method_decorator(login_required,name='dispatch')   
class BookingView(View):
    def get(self,request,*args,**kwargs):
        event_id=kwargs.get('id')
        eventdetail=Event.objects.get(id=event_id)
        form=BookingCreateForm()
        return render(request,'booking.html',{'form':form,'eventdetail':eventdetail})
    
    def post(self,request,*args, **kwargs):
        event_id=kwargs.get('id')
        eventdetail=Event.objects.get(id=event_id)
        form=BookingCreateForm(request.POST)
        if form.is_valid():
            # booking=Booking.objects.create(**form.cleaned_data,user=request.user,name=eventdetail)
            booking=form.save(commit=False)
            booking.user = request.user
            booking.name = eventdetail
            booking.save()

            client= razorpay.Client(auth=(RZP_API_KEY,RZP_KEY_SECRET))
            

            amount=eventdetail.price*100
        
            DATA = {
                "amount": int(amount),
                "currency": "INR",
                "receipt": "receipt#1",
                "notes": {
                    "key1": "value3",
                    "key2": "value2"
                }
            }
            payment=client.order.create(data=DATA)
            print(payment)     
            # booking.rzp_order_id=payment.get('id')
            order_id=payment.get('id')
            booking.rzp_order_id=order_id
            booking.save()
            context={
                'RZP_API_KEY':RZP_API_KEY,
                'amount':amount,
                'order_id':order_id,
                'amount_rupees': eventdetail.price,

            }
            return render(request,'payment.html',context)


        

# @method_decorator(csrf_exempt,name='dispatch')      
# class PaymentConfirmation(View):
#     def post(self,request,*args,**kwargs):
#         client=razorpay.Client(auth=(RZP_API_KEY,RZP_KEY_SECRET))
#         res=client.utility.verify_payment_signature(request.POST)
#         print(res)
#         order_id=request.POST.get('razorpay_order_id')
#         booking=Booking.objects.get(rzp_order_id=order_id)
#         booking.is_paid=True
#         booking.save()
#         return redirect('home_view')

# @method_decorator(csrf_exempt, name='dispatch')      
# class PaymentConfirmation(View):
#     def post(self, request, *args, **kwargs):
#         # 1. Check if it's a failure response from Razorpay
#         if 'error[code]' in request.POST:
#             error_desc = request.POST.get('error[description]')
#             messages.error(request, f"Payment Failed: {error_desc}")
#             return redirect('home_view')

#         # 2. Proceed with success logic
#         client = razorpay.Client(auth=(RZP_API_KEY, RZP_KEY_SECRET))
        
#         try:
#             # It's safer to use .get() to avoid MultiValueDictKeyError
#             order_id = request.POST.get('razorpay_order_id')
#             payment_id = request.POST.get('razorpay_payment_id')
#             signature = request.POST.get('razorpay_signature')

#             # Verify signature
#             params_dict = {
#                 'razorpay_order_id': order_id,
#                 'razorpay_payment_id': payment_id,
#                 'razorpay_signature': signature
#             }
#             client.utility.verify_payment_signature(params_dict)

#             # Update booking status
#             booking = Booking.objects.get(rzp_order_id=order_id)
#             booking.is_paid = True
#             booking.save()
#             return render(request,'success.html')
            
#         except Exception as e:
#             return render(request,'failure.html')
#             print(f"Error: {e}")
            
#         return redirect('home_view')







@method_decorator(csrf_exempt, name='dispatch')      
class PaymentConfirmation(View):
    def post(self, request, *args, **kwargs):
        if 'error[code]' in request.POST:
            error_desc = request.POST.get('error[description]', 'Unknown Error')
            messages.error(request, f"Payment Failed: {error_desc}")
            return render(request, 'failure.html')
        
        client = razorpay.Client(auth=(RZP_API_KEY, RZP_KEY_SECRET))
        
        order_id = request.POST.get('razorpay_order_id')
        payment_id = request.POST.get('razorpay_payment_id')
        signature = request.POST.get('razorpay_signature')

        params_dict = {
                'razorpay_order_id': order_id,
                'razorpay_payment_id': payment_id,
                'razorpay_signature': signature
            }
            
        client.utility.verify_payment_signature(params_dict)          
        booking = Booking.objects.get(rzp_order_id=order_id)
        booking.is_paid = True
        booking.save()
        return render(request, 'success.html', {'order_id': order_id})
            
         

    
@method_decorator(login_required,name='dispatch')     
class BookingdetailsView(View):
    def get(self,request,*args,**kwargs):
        bookings=Booking.objects.filter(user=request.user,is_paid=True)
        return render(request,'Bookingdetails.html',{'bookings':bookings})
    

@method_decorator(login_required,name='dispatch')  
class BookingDeleteView(View):
    def get(self,request,*args,**kwargs):
        booking_id=kwargs.get('id')
        booking=Booking.objects.get(id=booking_id)
        booking.delete()
        messages.success(request, "Booking cancelled successfully")
        return redirect('booking_details_view')






