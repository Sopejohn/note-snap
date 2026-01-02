from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

# Create your views here.
def signup(request):
    if request.user.is_authenticated:
        return redirect('notes')
    form = UserCreationForm()

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('notes')
    
    context = {'form' : form}
    return render(request, 'accounts/signup.html', context)

def landing(request):
    return render(request, 'accounts/landing.html')

@login_required
def profile(request):
    return render(request, 'accounts/profile.html')
