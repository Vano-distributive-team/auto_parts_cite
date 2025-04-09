from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import AutoPart
from django.db.models import Q
import random
import logging
import json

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
    return render(request, 'parts_list.html', {'parts': parts})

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
