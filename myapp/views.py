from django.shortcuts import render,redirect
from .models import * 
import random
from django.core.mail import send_mail
from django.conf import settings
import razorpay

# Create your views here.

def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def blog(request):
    return render(request,'blog.html')

def contact(request):
    return render(request,'contact.html')

def signup(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.POST['email'])
            msg="Email already Exists!!"
            return render(request,"signup.html",{'msg':msg})

        except:
            if request.POST['password']==request.POST['cpassword']:
                User.objects.create(
                    name=request.POST['name'],
                    email=request.POST['email'],
                    mobile=request.POST['mobile'],
                    password=request.POST['password'],
                    profile=request.FILES['profile'],
                    usertype=request.POST['usertype'],
                )
                msg="Signup Successfully!!"
                return render(request,"signup.html",{'msg':msg})
                
            else:
                msg="Password and Confirm Password does not mathch!!"
                return render(request,"signup.html",{'msg':msg})
            
    else:
        return render(request,"signup.html")

def login(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.POST['email'])
            if user.password==request.POST['password']:
                request.session['email']=user.email
                request.session['profile']=user.profile.url
                if user.usertype=="customer":
                    return redirect('index')

                else:
                    return redirect('mindex')
            else:
                msg="password does not match!!"
                return render(request,"login.html",{'msg':msg})
        except:
            msg="Email does not exist!!"
            return render(request,"login.html",{'msg':msg})

    return render(request,'login.html')

def logout(request):
    del request.session['email']
    del request.session['profile']
    return redirect('login')

def fpass(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.POST['email'])
            otp=random.randint(1001,9999)
            subject='OTP for forget-password'
            message='Hi,'+user.name+'your OTP is'+str(otp)
            email_from=settings.EMAIL_HOST_USER
            recipient_list=[user.email,]
            send_mail(subject,message,email_from,recipient_list)
            request.session['email']=user.email
            request.session['otp']=otp
            return render(request,'otp.html')
        except:
            msg="Email does not exist!!"
            return render(request,'fpass.html',{'msg':msg})

    else:
        return render(request,'fpass.html') 

def otp(request):
    try:
        uotp=int(request.POST['uotp'])
        otp=int(request.session['otp'])
        
        if otp==uotp:
            del request.session['otp']
            return redirect('newpass')
        else:
            msg="Invalid OTP!!"
            return render(request,'otp.html',{'msg':msg})
    except:
        return render(request,'otp.html')

def newpass(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.session['email'])
            
            if request.POST['password']==request.POST['cpassword']:
                user.password=request.POST['password']
                user.save()
                del request.session['email']
                return redirect('login')
            else:
                msg="New Password & Confirm Password does not match!!"
                return render(request,'newpass.html',{'msg':msg})
                
        except:
            pass
    return render(request,'newpass.html')

def uprofile(request):
    user=User.objects.get(email=request.session['email'])
    if request.method=="POST":
        user.name=request.POST['name']
        user.mobile=request.POST['mobile']
        try:
            user.profile=request.FILES['profile']
            user.save()
            request.session['profile']=user.profile.url 
        except:
            pass    
        user.save()
        if user.usertype=="customer":
            return redirect('index')
        else:
            return redirect('mindex')
    if user.usertype=="customer":
        return render(request,'uprofile.html',{'user':user})   
    else:
        return render(request,'muprofile.html',{'user':user})  

def changepass(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.session['email'])

            if user.password == request.POST['oldpassword']:

                if request.POST['password']==request.POST['cpassword']:
                    user.password=request.POST['password']
                    user.save()
                    del request.session['email']

                    msg = "Password Change Successfully!!"
                    return render(request,'login.html',{'msg':msg})

                else:
                    msg="Password and Confirm Password does not match!!"
                    return render(request,'changepass.html',{'msg':msg})

            else:
                msg="Current Password is incorrect!!"
                return render(request,'changepass.html',{'msg':msg})

        except:
            pass

    else:
        return render(request,"changepass.html")
def add(request):
    if request.method == "POST":
        try:
            user = User.objects.get(email=request.session['email'])

            Movie.objects.create(
                mname=request.POST['mname'],
                mprice=request.POST['mprice'],
                mdesc=request.POST['mdesc'],
                mimage=request.FILES['mimage'],
                mcategory=request.POST['mcategory'],
                user=user
            )

            msg = "Movie Added Successfully!!"
            return render(request, 'add.html', {'msg': msg})

        except:
            pass

    return render(request, 'add.html')

def view(request):
    user = User.objects.get(email=request.session['email'])
    movie = Movie.objects.filter(user=user)
    return render(request, 'view.html', {'movie': movie})

def edit(request, pk):
    user = User.objects.get(email=request.session['email'])
    movie = Movie.objects.get(pk=pk)

    if request.method == "POST":
        movie.mname = request.POST['mname']
        movie.mprice = request.POST['mprice']
        movie.mdesc = request.POST['mdesc']
        movie.mcategory = request.POST['mcategory']

        try:
            movie.mimage = request.FILES['mimage']
        except:
            pass

        movie.save()
        return redirect('view')

    return render(request, 'edit.html', {'movie': movie})

def delete(request, pk):
    user = User.objects.get(email=request.session['email'])
    movie = Movie.objects.get(pk=pk)
    movie.delete()
    return redirect('view')

def movies(request):
    movie = Movie.objects.all()
    return render(request, 'movies.html', {'movie': movie})

def mindex(request):
    return render(request,'mindex.html')
    
def ticket(request):
    return render(request,'ticket.html')

def book_ticket(request, pk):
    movie = Movie.objects.get(pk=pk)
    user = User.objects.get(email=request.session['email'])

    qty = 1

    if request.method == "POST":

        qty = int(request.POST.get('qty', 1))

        if 'plus' in request.POST:
            qty += 1

        elif 'minus' in request.POST:
            qty -= 1

        if qty < 1:
            qty = 1

        total = movie.mprice * qty
        discount = 0

        if qty > 10:
            discount = 15
        elif qty > 5:
            discount = 10

        price = total - (total * discount / 100)

        if 'plus' in request.POST or 'minus' in request.POST or 'calculate' in request.POST:

            return render(request, 'book_ticket.html', {
                'movie': movie,
                'qty': qty,
                'total': total,
                'discount': discount,
                'price': price,
                'show_date': request.POST.get('show_date'),
                'show_time': request.POST.get('show_time')
            })

        Booking.objects.create(
            user=user,
            movie=movie,
            show_date=request.POST['show_date'],
            show_time=request.POST['show_time'],
            qty=qty,
            price=price
        )

        return redirect('my_bookings')

    return render(request, 'book_ticket.html', {
        'movie': movie,
        'qty': qty,
        'total': movie.mprice,
        'discount': 0,
        'price': movie.mprice
    })
    
def my_bookings(request):
    user = User.objects.get(email=request.session['email'])
    booking = Booking.objects.filter(user=user)

    return render(request, 'my_bookings.html', {'booking': booking})

def payment(request, pk):
    if 'email' not in request.session:
        return redirect('login')

    user = User.objects.get(email=request.session['email'])
    booking = Booking.objects.get(id=pk, user=user)

    client = razorpay.Client(auth=(settings.RAZORPAY_API_KEY, settings.RAZORPAY_API_SECRET))

    order = client.order.create({'amount': booking.price * 100,'currency': 'INR','receipt': 'booking_' + str(booking.id)})

    return render(request, 'payment.html', {
    'booking': booking,
    'order_id': order['id'],
    'amount': booking.price * 100,
    'key_id': settings.RAZORPAY_API_KEY
})

def success(request, pk):
    if 'email' not in request.session:
        return redirect('login')

    user = User.objects.get(email=request.session['email'])
    booking = Booking.objects.get(id=pk, user=user)

    if request.method == "POST":
        payment_id = request.POST.get('payment_id')
        order_id = request.POST.get('order_id')
        signature = request.POST.get('signature')

        client = razorpay.Client(
            auth=(settings.RAZORPAY_API_KEY, settings.RAZORPAY_API_SECRET)
        )
        try:
            client.utility.verify_payment_signature({
                'razorpay_order_id': order_id,
                'razorpay_payment_id': payment_id,
                'razorpay_signature': signature
            })
            payment = client.payment.fetch(payment_id)

            if payment['status'] == 'captured':
                booking.payment = True
                booking.save()

                return render(request, 'ticket.html', {'booking': booking,'payment_id': payment_id})

            return redirect('my_bookings')

        except Exception as e:
            print(e)
            return redirect('my_bookings')
        
    return redirect('my_bookings')

def cancel_booking(request, pk):
    user = User.objects.get(email=request.session['email'])
    booking = Booking.objects.get(id=pk, user=user)
    booking.delete()
    return redirect('my_bookings')