from django.shortcuts import render, redirect
from .forms import EventForm, ParticipantFormSet
from .models import Participant

def create_event(request):
    if request.method == 'POST':
        event_form = EventForm(request.POST)
        formset = ParticipantFormSet(request.POST)

        if event_form.is_valid() and formset.is_valid():
            event = event_form.save()

            for form in formset:
                if form.cleaned_data.get("email"):
                    Participant.objects.create(event=event, **form.cleaned_data["email"])

            return redirect('event_success')

    else:
        event_form = EventForm()
        formset = ParticipantFormSet()

    return render(request, 'event_form.html', {'form': event_form, 'formset': formset})