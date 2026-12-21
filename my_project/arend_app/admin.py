from django.contrib import admin
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin
from .models import Amenity, Avatar, Booking, City, Prop_Image, Property, Review, UserProfile

class PropImageInline(admin.TabularInline):
    model = Prop_Image
    extra = 1

@admin.register(Property)
class PropertyAdmin(TranslationAdmin):
    inlines = [PropImageInline]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

admin.site.register(UserProfile)
admin.site.register(City)
admin.site.register(Avatar)
admin.site.register(Booking)
admin.site.register(Review)
admin.site.register(Amenity)