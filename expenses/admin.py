

# Register your models here.
from django.contrib import admin
from django.http import HttpResponse
import csv
from .models import Expense, Budget
from .models import Category
from .models import Feedback
from .models import SystemLog
from .models import Notification
from .models import UpcomingBill

admin.site.register(Expense)
admin.site.register(Budget)
admin.site.register(UpcomingBill)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('title', 'amount', 'category', 'date')
    list_filter = ('category', 'date')
    search_fields = ('title',)
    ordering = ('-date',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active']

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'message', 'created_at')
    search_fields = ('user__username', 'message')
    ordering = ('-created_at',)  

@admin.register(SystemLog)
class SystemLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'action', 'created_at')
    search_fields = ('user__username', 'action')
    ordering = ('-created_at',)    

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('message', 'created_at')
    search_fields = ('message',)
    ordering = ('-created_at',)    