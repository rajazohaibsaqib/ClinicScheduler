from django.db import models

# Create your models here.
class Doctor(models.Model):
    name = models.CharField(max_length=100)
    speicialization = models.CharField(max_length=100)
    avaible_days = models.CharField(max_length=100)


    def __str__(self):
        return self.name
    
class Appointment(models.Model):
    doctor=models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient_name = models.CharField(max_length=100)
    email=models.EmailField()
    date= models.DateField()


    def __str__(self):
        return f"{self.patient_name} - {self.doctor.name} on {self.date}"
    