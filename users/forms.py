from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile
from word_cards.models import Interest

class SignUpForm(UserCreationForm):
    language_level = forms.ChoiceField(choices=Profile.LANGUAGE_LEVELS, label='Уровень языка')
    notification_enabled = forms.BooleanField(required=False, label='Получать уведомления')
    interests = forms.ModelMultipleChoiceField(
        queryset=Interest.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label='Интересы'
    )

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
            profile = user.profile
            profile.language_level = self.cleaned_data['language_level']
            profile.notification_enabled = self.cleaned_data['notification_enabled']
            profile.interests.set(self.cleaned_data['interests'])
            profile.save()
        return user

class ProfileEditForm(forms.ModelForm):
    interests = forms.CharField(required=False, label='Интересы')
    notification_enabled = forms.BooleanField(required=False, label='Получать уведомления')

    class Meta:
        model = Profile
        fields = ['language_level', 'interests', 'notification_enabled']

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

    def save(self, commit=True):
        profile = super().save(commit=commit)
        return profile