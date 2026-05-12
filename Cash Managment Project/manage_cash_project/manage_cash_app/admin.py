from django.contrib import admin
from manage_cash_app.models import*
# Register your models here.
admin.site.register(AuthUserModel)
admin.site.register(CashModel)
admin.site.register(ExpenseModel)
