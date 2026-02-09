from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import CompassForm
from .models import Instruction


def compass_view(request):
    if request.method == 'POST':
        form = CompassForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('compass')
    else:
        form = CompassForm()

    instructions = Instruction.objects.all().order_by('-id')

    context = {
        'form': form,
        'instructions': instructions
    }
    return render(request, 'compass.html', context)


def add_instruction(request):
    instr = Instruction.objects.create(
        direction='EAST',
        distance_nm=50,
        description="Întoarce la dreapta către port",
        previous_instruction=None,
        risk_level=10
    )
    return HttpResponse(f"Instrucțiune #{instr.id} creată cu succes! <a href='/compass/'>Înapoi la Compass</a>")