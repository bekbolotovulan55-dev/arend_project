from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    Role_Choise = (
    ('guest', 'Guest'),
    ('host', 'Host'),
    ('admin', 'Admin')
    )
    username = models.CharField(max_length = 32, unique=True)
    email = models.EmailField()
    password = models.CharField(max_length = 32)
    role = models.CharField(max_length = 32, choices=Role_Choise, default='guest')
    phone_number = PhoneNumberField()

class Avatar(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='avatar_image')
    avatar_image = models.ImageField(upload_to='photo_room/')

class City(models.Model):
    city_name = models.CharField(max_length=64,unique=True)
    city_image = models.ImageField(upload_to='photo_city/')


class Property(models.Model):
    Rule_Choise = (
    ('no_smoking', 'No Sboking'),
    ('no_pets', 'no pets'),
    ('ect', 'ect')
    )
    Type_Choise = (
        ('apartament', 'apartament'),
        ('studio', 'studio'),
        ('bomjatnik', 'bomjatnik')
    )
    title = models.CharField(max_length = 100)
    price = models.PositiveSmallIntegerField()
    description = models.TextField()
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='property_city')
    rule = models.CharField(max_length = 32, choices=Rule_Choise, default='no_smoking')
    type = models.CharField(max_length = 32, choices=Type_Choise, default='apartament')
    max_guests = models.PositiveSmallIntegerField()
    address = models.CharField(max_length=100)
    bathrooms = models.PositiveSmallIntegerField()
    bedrooms = models.PositiveSmallIntegerField()
    owner = models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name="owner_prop",)
    active = models.BooleanField(default=True)

class Prop_Image(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='prop_image')
    prop_image = models.ImageField(upload_to='photo_room/')

class Booking(models.Model):
    Status_Choise = (
    ('pending', 'Pending'),
    ('approved', 'Approved'),
    ('rejected', 'Rejected'),
    ('canceled', 'Canceled'),
    )
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='prop_booking')
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='prop_guest')
    check_in = models.DateField()
    check_out = models.DateField()
    status = models.CharField(max_length = 32, choices=Status_Choise, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='review_prop')
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='review_guest')
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 11)],
                                              null=True, blank=True)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Amenity(models.Model):
    name = models.CharField(max_length=64,unique=True)
    icon = models.ImageField(upload_to='photo_city/')
    property = models.ManyToManyField(Property, related_name='amenity_prop')
