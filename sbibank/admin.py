from django.contrib import admin
from .models import createaccount
from .models import login

# Register your models here.
admin.site.register(createaccount)
admin.site.register(login)
