from django.contrib import admin
from .models import User, Category, FinancialSnapshot, Expense

admin.site.register(User)
admin.site.register(Category)
admin.site.register(FinancialSnapshot)
admin.site.register(Expense)
