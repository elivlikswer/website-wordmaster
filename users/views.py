from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import LogoutView
from .forms import SignUpForm, ProfileEditForm
from .models import Profile
from word_cards.models import WordCard, UserProgress  # добавили UserProgress

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('/collections/')  # перенаправляем на коллекции
    else:
        form = SignUpForm()
    return render(request, 'users/signup.html', {'form': form})

@login_required
def profile_view(request):
    profile = request.user.profile

    # Количество карточек, релевантных интересам пользователя
    user_interests = profile.interests.all()
    total_cards = WordCard.objects.filter(interests__in=user_interests).distinct().count()

    # Количество выученных слов пользователем
    learned_cards = UserProgress.objects.filter(user=request.user, is_known=True).count()

    context = {
        'profile': profile,
        'user': request.user,
        'total_cards': total_cards,
        'learned_cards': learned_cards,
        'joined_date': request.user.date_joined,
    }
    return render(request, 'users/profile.html', context)

@login_required
def profile_edit(request):
    profile = request.user.profile

    if request.method == 'POST':
        form = ProfileEditForm(request.POST, instance=profile, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль успешно обновлён!')
            return redirect('profile')
    else:
        form = ProfileEditForm(instance=profile, user=request.user)

    return render(request, 'users/profile_edit.html', {'form': form})

class CustomLogoutView(LogoutView):
    next_page = '/login/'