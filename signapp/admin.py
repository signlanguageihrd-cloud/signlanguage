from django.contrib import admin

from signapp.models import *

# Register your models here.
admin.site.register(LoginTable)
admin.site.register(UserTable)
admin.site.register(Complaint)
admin.site.register(Feedback)
