from django.shortcuts import render
from .models import Info
from .models import Reward


# Create your views here.
def index(request):
    infos = Info.objects.all()
    return render(request, 'index.html', {'infos' : infos})

def about(request):
     rewards = Reward.objects.all()
     return render(request, 'about.html', {'rewards' : rewards})
