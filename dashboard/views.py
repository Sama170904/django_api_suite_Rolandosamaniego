from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
import requests
from django.conf import settings

@login_required
def index(request):
    try:
        response = requests.get(settings.API_URL, timeout=10)  # URL de la API
        if response.status_code == 200:
            posts = response.json()  # Convertir la respuesta a JSON
            total_responses = len(posts)
        else:
            total_responses = 0
    except Exception:
        total_responses = 0

    data = {
        'title': "Landing Page' Dashboard",
        'total_responses': total_responses,
    }

    return render(request, 'dashboard/index.html', data)
