
from django.shortcuts import redirect, render
from rest_framework import viewsets

from .models import Category, Event
from .serializers import EventSerializer


def calendar_view(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        date = request.POST.get('date')
        time = request.POST.get('time')
        place = request.POST.get('place')
        category_id = request.POST.get('category')

        Event.objects.create(
            title=title,
            description=description,
            date=date,
            time=time,
            place=place,
            category_id=category_id
        )

        return redirect('calendar')

    events = Event.objects.all()

    category_id = request.GET.get('category')

    if category_id:
        events = events.filter(category_id=category_id)

    sort = request.GET.get('sort', 'date')

    if sort == 'latest':
        events = events.order_by('-date', '-time')
    elif sort == 'title':
        events = events.order_by('title')
    else:
        events = events.order_by('date', 'time')

    return render(request, 'calendar_app/calendar.html', {
        'events': events,
        'categories': Category.objects.all()
    })


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
