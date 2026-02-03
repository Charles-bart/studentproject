from django.shortcuts import render
from .models import Student

def profile(request):
    student = Student.objects.all()
    return render(request,'students/profile.html',{'student':student})

# Create your views here.
