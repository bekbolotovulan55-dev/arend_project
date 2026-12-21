from modeltranslation.translator import TranslationOptions,register
from .models import Amenity, City, Property


@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title', 'description', 'address')


@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)


@register(Amenity)
class AmenityTranslationOptions(TranslationOptions):
    fields = ('name',)