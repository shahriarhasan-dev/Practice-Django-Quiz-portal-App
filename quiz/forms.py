from django import forms
from django.contrib.auth.models import User
from .models import Participant, Quiz, Question, Option

class SignupForm(forms.Form):
    ROLE_CHOICES = [('participant', 'Participant'), ('admin', 'Admin')]
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.RadioSelect)

class QuizForm(forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ['title', 'description']

class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ['question']

class OptionForm(forms.ModelForm):
    class Meta:
        model = Option
        fields = ['option', 'is_correct']
