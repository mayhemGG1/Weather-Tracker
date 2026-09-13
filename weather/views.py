from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect, get_object_or_404

from .forms import CityForm
from .models import City, WeatherRecord
from .services import fetch_weather, WeatherAPIError


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Реєстрація успішна!")
            return redirect('dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})


@login_required
def dashboard(request):
    cities = request.user.cities.all()
    return render(request, 'weather/dashboard.html', {'cities': cities})


@login_required
def add_city(request):
    if request.method == 'POST':
        form = CityForm(request.POST)
        if form.is_valid():
            city = form.save(commit=False)
            city.user = request.user
            city.save()

            try:
                weather_data = fetch_weather(city.name)
                WeatherRecord.objects.create(
                    city=city,
                    temperature=weather_data['temperature'],
                    description=weather_data['description'],
                    humidity=weather_data['humidity'],
                )
                messages.success(request, f"Місто {city.name} додано.")
                return redirect('dashboard')
            except WeatherAPIError as e:
                city.delete()
                messages.error(request, str(e))
    else:
        form = CityForm()

    return render(request, 'weather/add_city.html', {'form': form})


@login_required
def city_detail(request, city_id):
    city = get_object_or_404(City, id=city_id, user=request.user)
    records = city.records.all()

    # для графіка потрібен хронологічний порядок (від старого до нового)
    chronological = list(records)[::-1]
    chart_labels = [r.fetched_at.strftime('%d.%m %H:%M') for r in chronological]
    chart_temps = [r.temperature for r in chronological]

    return render(request, 'weather/city_detail.html', {
        'city': city,
        'records': records,
        'chart_labels': chart_labels,
        'chart_temps': chart_temps,
    })


@login_required
def refresh_city(request, city_id):
    city = get_object_or_404(City, id=city_id, user=request.user)
    try:
        weather_data = fetch_weather(city.name)
        WeatherRecord.objects.create(
            city=city,
            temperature=weather_data['temperature'],
            description=weather_data['description'],
            humidity=weather_data['humidity'],
        )
        messages.success(request, f"Погоду для {city.name} оновлено.")
    except WeatherAPIError as e:
        messages.error(request, str(e))
    return redirect('city_detail', city_id=city.id)