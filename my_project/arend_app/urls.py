from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    AmenityListAPIView, AmenityDetailAPIView,
    BookingListAPIView, BookingDetailAPIView,
    CityViewSet,
    PropertyListAPIView, PropertyDetailAPIView, PropertyCraeteAPIView,
    ReviewListAPIView, ReviewDetailAPIView,
    UserProfileListAPIView,UserProfileDetailAPIView,
    PropImageViewSet, RegisterView, LoginView, LogoutView
)

router = DefaultRouter()


router.register(r'cities', CityViewSet)
router.register(r'prop_images', PropImageViewSet)


urlpatterns = [
    path('api/', include(router.urls)),

    path('register/', RegisterView.as_view(), name='user_register'),
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='user_logout'),

    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('amenity/', AmenityListAPIView.as_view(), name='amenity_list'),
    path('amenity/<int:pk>/', AmenityDetailAPIView.as_view(), name='amenity_detail'),
    path('property/', PropertyListAPIView.as_view(), name='property_list'),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view(), name='property_detail'),
    path('property/create/', PropertyCraeteAPIView.as_view(), name='property_detail'),

    path('review/', ReviewListAPIView.as_view(), name='review_list'),
    path('review/<int:pk>/', ReviewDetailAPIView.as_view(), name='review_detail'),
    path('booking/', BookingListAPIView.as_view(), name='booking_list'),
    path('booking/<int:pk>/', BookingDetailAPIView.as_view(), name='booking_detail'),
]