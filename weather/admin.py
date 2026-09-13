from django.contrib import admin
from .models import City, WeatherRecord


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'user')
    list_filter = ('country',)
    search_fields = ('name',)


@admin.register(WeatherRecord)
class WeatherRecordAdmin(admin.ModelAdmin):
    list_display = ('city', 'temperature', 'description', 'humidity', 'fetched_at')
    list_filter = ('fetched_at',)