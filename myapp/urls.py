"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from myapp import views

urlpatterns = [
    path('index/', views.index, name='index'),
    path('mindex/', views.mindex, name='mindex'),
    path('about/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login, name='login'),
    path('movies/', views.movies, name='movies'),
    path('signup/', views.signup, name='signup'),
    path('ticket/', views.ticket, name='ticket'),
    path('fpass/', views.fpass, name='fpass'),
    path('otp/', views.otp, name='otp'),
    path('newpass/', views.newpass, name='newpass'),
    path('logout/', views.logout, name='logout'),
    path('uprofile/', views.uprofile, name='uprofile'),
    path('changepass/', views.changepass, name='changepass'),
    path('add/', views.add, name='add'),
    path('view/', views.view, name='view'),
    path('edit/<int:pk>/', views.edit, name='edit'),
    path('delete/<int:pk>/', views.delete, name='delete'),
    path('book_ticket/<int:pk>/', views.book_ticket, name='book_ticket'),
    path('my_bookings/', views.my_bookings, name='my_bookings'),
    path('cancel_booking/<int:pk>/', views.cancel_booking, name='cancel_booking'),
    path('payment/<int:pk>/', views.payment, name='payment'),
    path('success/<int:pk>/', views.success, name='success'),
]