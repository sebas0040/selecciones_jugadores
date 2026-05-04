from django.shortcuts import render
from django.views.generic import ListView
from django.views.generic import DetailView
from album.models import Team
from album.models import Player

class TeamListView(ListView):
    model = Team

class PlayerListView(ListView):
    model = Player
    
class PlayerDetailView(DetailView):
    model = Player
    
class TeamDetailView(DetailView):
    model = Team