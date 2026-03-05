from django.contrib import admin
from .models import Product
from .models import Student
from .models import UserRegistration
from .models import Motordealership

# Register your models here.
admin.site.register(Product)
admin.site.register(Student)
admin.site.register(UserRegistration)
admin.site.register(Motordealership)