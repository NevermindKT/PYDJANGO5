from django import forms
from django.forms import formset_factory
from .models import Event, Participant

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'date']

class ParticipantForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = ['email']

ParticipantFormSet = formset_factory(ParticipantForm, extra=1)