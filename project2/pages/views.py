from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm
from .models import UserProfile

def accueil(request):
    x = {'name': 'malek'}
    return render(request, 'pages/accueil.html', x)

def about(request):
    return render(request, 'pages/about.html')



def account(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            full_name = form.cleaned_data.get('full_name')
            phone = form.cleaned_data.get('phone')
            birthday = form.cleaned_data.get('birthday')

            profile, created = UserProfile.objects.get_or_create(user=user)
            profile.full_name = full_name
            profile.phone = phone
            profile.birthday = birthday
            profile.save()

            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'pages/account.html', {'form': form})














# Create your views here.
