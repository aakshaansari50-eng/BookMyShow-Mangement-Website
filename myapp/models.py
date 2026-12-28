from django.db import models
from django.utils import timezone

# Create your models here.
class User(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField(unique=True)
    mobile=models.BigIntegerField(unique=True)
    password=models.CharField(max_length=20)
    oldpassword=models.CharField(max_length=20,default="")
    profile=models.ImageField(default="",upload_to="profile/")
    usertype=models.CharField(max_length=20,default="customer")

    def __str__(self):
        return f"{self.name}"

class Movie(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = (
        ("bollywood", "Bollywood"),
        ("hollywood", "Hollywood"),
        ("south", "South Indian"),
    )
    mcategory = models.CharField(max_length=30, choices=category)
    mname = models.CharField(max_length=100)
    mprice = models.IntegerField()
    mdesc = models.TextField()
    mimage = models.ImageField(default="", upload_to="movies/")

    def __str__(self):
        return f"{self.mname}"


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    ttime = models.DateTimeField(default=timezone.now)
    show_date = models.DateField()
    show_time = models.CharField(max_length=20)
    qty = models.IntegerField(default=1)
    price = models.IntegerField()
    payment = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.movie}"