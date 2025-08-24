from django.shortcuts import render
from .models import SensorData

def index(request):
    sensors = SensorData.objects.all()
    alerts = SensorData.objects.filter(co2_level__gt=1000)
    return render(request, 'fireandsmokedetection/home.html', {'sensors': sensors, 'alerts': alerts})
