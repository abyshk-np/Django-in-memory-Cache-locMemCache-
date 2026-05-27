
from django.shortcuts import render
from .models import ytuser
from django.core.cache import cache


def user_list(request):

    users = cache.get('users_data')

    if not users:
        print("Cache miss: Fetching data from database")

        users = ytuser.objects.all()

        cache.set('users_data', users, timeout=60)

    else:
        print("Cache hit: Fetching data from cache")

    return render(request, 'user_list.html', {'users': users})