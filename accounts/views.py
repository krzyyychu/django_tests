# accounts/views.py
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.shortcuts import render
from django.views.generic import CreateView
from accounts.models import Ballot

from django.contrib.auth.decorators import login_required


class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = "registration/signup.html"

@login_required
def get_ballots(request):
    ballots = Ballot.objects.filter(username=request.user)
    context = {
        'ballots':ballots
    }
    return render(request, 'home.html', context)