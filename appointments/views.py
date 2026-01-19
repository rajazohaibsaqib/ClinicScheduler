from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponse
from .models import Doctor, Appointment
from .froms import AppointmentForm

# Create your views here.

def doctor_list(request):
    doctors=Doctor.objects.all()
    return render(request,'doctor_list.html',{'doctors':doctors})


def book_appointment(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.doctor = doctor
            appointment.save()
            return redirect('appointment_success')  # Return redirect after POST success
    else:
        form = AppointmentForm()  # For GET request, create empty form

    # Return response for both GET and invalid POST
    return render(request, 'book_appointment.html', {'form': form, 'doctor': doctor})

def appointment_success(request):
    return render(request, 'appointment_success.html')


