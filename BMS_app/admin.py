from django.contrib import admin
from BMS_app.models import User,Bank_account,Transaction

admin.site.register(User)
admin.site.register(Bank_account)
admin.site.register(Transaction)
