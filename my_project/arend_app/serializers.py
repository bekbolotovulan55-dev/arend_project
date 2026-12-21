from rest_framework import serializers
from .models import Amenity, Avatar, Booking, City, Prop_Image, Property, Review, UserProfile
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class AvatarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avatar
        fields = ['id', 'avatar_image']


class UserProfileListSerializer(serializers.ModelSerializer):
    avatar_image = AvatarSerializer(many=True, read_only=True)
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'email', 'password',
            'role', 'phone_number', 'avatar_image',]

class UserProfileDetailSerializer(serializers.ModelSerializer):
    avatar_image = AvatarSerializer(many=True, read_only=True)
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'email', 'password',
            'role', 'phone_number', 'avatar_image',]

class PropImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prop_Image
        fields = ['id', 'prop_image']


class AmenityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = ['id', 'name', 'icon']

class AmenityDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = ['name', 'icon']

class PropertyListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = ['id', 'title']

class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_image']

class PropertyDetailSerializer(PropertyListSerializer):
    amenity_prop = AmenityListSerializer(many=True, read_only=True)
    prop_image = PropImageSerializer(many=True, read_only=True)
    city = CitySerializer()
    class Meta:
        model = Property
        fields = ['title', 'price', 'city', 'rule', 'type',
            'max_guests', 'address', 'bathrooms', 'bedrooms',
            'owner', 'active', 'prop_image', 'amenity_prop',]


class BookingListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id','property','guest','check_in','check_out','status']

class BookingDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

class ReviewListSerializer(serializers.ModelSerializer):

    class Meta:
        model = Review
        fields = ['id','rating', 'comment','created_at']

class ReviewDetailSerializer(serializers.ModelSerializer):
    review_prop = PropertyListSerializer()
    review_guest = UserProfileListSerializer()
    class Meta:
        model = Review
        fields = ['review_prop', 'review_guest', 'rating', 'comment','created_at']