from django.shortcuts import render,redirect
from .models import UserRegistration
from .models import Motordealership

# Create your views here.
def home(request):
    if request.method == "POST":
        first_name = request.POST.get("fname")
        last_name = request.POST.get("lname")
        email = request.POST.get("email")
        date_of_birth = request.POST.get("dob")
        query=UserRegistration(
            first_name=first_name,
            last_name=last_name,
            email=email,
            date_of_birth=date_of_birth,)
        query.save()
        return redirect("/")
    return render(request,'form.html')

def home(request):
    if request.method == "POST":
        name = request.POST.get("name")
        cartype = request.POST.get("cartype")
        price = request.POST.get("price")
        numberplate = request.POST.get("numberplate")
        query=Motordealership(
            name=name,
            cartype=cartype,
            price=price,
            numberplate=numberplate)
        query.save()
        return redirect("/")
    return render(request,'form_2.html')