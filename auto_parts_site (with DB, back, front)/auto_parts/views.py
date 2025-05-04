from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import AutoPart
from django.db.models import Q
import random
import logging
import json
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

logger = logging.getLogger(__name__)

def index(request):
    # Получение всех запчастей и выбор 10 случайных
    all_parts = list(AutoPart.objects.all())
    random_parts = random.sample(all_parts, min(len(all_parts), 10))
    return render(request, 'index.html', {'random_parts': random_parts})

def product_detail(request, part_id):
    part = get_object_or_404(AutoPart, id=part_id)
    return render(request, 'product_detail.html', {'part': part})

def advanced_search(request):
    filtered_parts = None
    if request.GET:
        query = request.GET.get('query', '')
        is_analog = request.GET.get('is_analog')
        min_price = request.GET.get('min_price')
        max_price = request.GET.get('max_price')

        filtered_parts = AutoPart.objects.all()

        if query:
            filtered_parts = filtered_parts.filter(
                Q(name__icontains=query) | 
                Q(article__icontains=query) | 
                Q(car_models__icontains=query)
            )

        if is_analog:
            filtered_parts = filtered_parts.filter(is_analog=(is_analog.lower() == 'true'))

        if min_price:
            filtered_parts = filtered_parts.filter(price__gte=min_price)

        if max_price:
            filtered_parts = filtered_parts.filter(price__lte=max_price)

    return render(request, 'advanced-search.html', {
        'filtered_parts': filtered_parts
    })

def parts_list(request):
    parts = AutoPart.objects.all()
    category = request.GET.get('category')
    
    if category:
        parts = parts.filter(category=category)
        category_name = dict(AutoPart.CATEGORY_CHOICES).get(category, category)
    else:
        category_name = None

    return render(request, 'parts_list.html', {
        'parts': parts,
        'category': category_name
    })

def search_results(request):
    query = request.GET.get('query', '')
    filtered_parts = AutoPart.objects.all()

    if query:
        filtered_parts = filtered_parts.filter(
            Q(name__icontains=query) | 
            Q(article__icontains=query) | 
            Q(car_models__icontains=query)
        )

    return render(request, 'search-results.html', {
        'filtered_parts': filtered_parts,
        'query': query
    })

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация успешна!')
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Вы успешно вошли в систему!')
            return redirect('index')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль.')
    return render(request, 'login.html')

def categories_view(request):
    # Define the main categories with their descriptions and query parameters
    categories = [
        {
            'name': 'Двигатель',
            'description': 'Запчасти для двигателя',
            'category': 'engine'
        },
        {
            'name': 'Трансмиссия',
            'description': 'Детали трансмиссии',
            'category': 'transmission'
        },
        {
            'name': 'Тормозная система',
            'description': 'Компоненты тормозной системы',
            'category': 'brakes'
        },
        {
            'name': 'Подвеска',
            'description': 'Детали подвески',
            'category': 'suspension'
        },
        {
            'name': 'Электрика',
            'description': 'Электрические компоненты',
            'category': 'electrical'
        },
        {
            'name': 'Кузовные детали',
            'description': 'Детали кузова',
            'category': 'body'
        }
    ]
    return render(request, 'categories.html', {'categories': categories})

def contacts_view(request):
    # Contact information could be moved to settings or database in a production environment
    contact_info = {
        'phone': '+7 (980) 053-66-19',
        'email': 'info@motuz-motors.ru',
        'address': 'Архангельск, ул. Ильича, 52',
        'working_hours': {
            'weekdays': '9:00 - 18:00',
            'saturday': '10:00 - 16:00',
            'sunday': 'выходной'
        },
        # Coordinates for the map
        'coordinates': {
            'lat': 64.541753,
            'lng': 40.575387
        }
    }
    return render(request, 'contacts.html', {'contact_info': contact_info})
