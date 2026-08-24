from django.shortcuts import render, get_object_or_404
from django.db.models import Count
from .models import Quest, Location

# Create your views here.

def home(request):
    total_quests = Quest.objects.count()
    available_quests = Quest.objects.filter(is_completed = False).count()
    completed_quests = Quest.objects.filter(is_completed = True).count()
    context = {
        'total_quests': total_quests,
        'available_quests': available_quests,
        'completed_quests': completed_quests
    }
    return render(request, 'quests/home.html', context)

def quest_list(request):
    status_filter = request.GET.get('status', 'all')
    if status_filter == 'available':
        quests = Quest.objects.filter(is_completed = False)
    elif status_filter == 'completed':
        quests = Quest.objects.filter(is_completed = True)
    else: 
        quests = Quest.objects.all()