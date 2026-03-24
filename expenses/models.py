from django.db import models
from django.contrib.auth.models import User
from datetime import datetime
from django.core.validators import MinValueValidator
class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.name


class Expense(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.CharField(max_length=255, blank=True)
    receipt = models.ImageField(upload_to='receipts/', blank=True, null=True)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Transactions"
        verbose_name_plural = "Transactions"

    def __str__(self):
        return f"{self.user.username} - {self.amount}"
    
class Budget(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    month = models.IntegerField()
    year = models.IntegerField(default=datetime.now().year)
    amount = models.PositiveIntegerField(
    validators=[MinValueValidator(1)]
)
    
    class Meta:
        verbose_name = "Budgets"
        verbose_name_plural = "Budgets"


    class Meta:
        unique_together = ('user', 'month', 'year')

    def __str__(self):
        return f"{self.user.username} - {self.month}/{self.year}"

class UpcomingBill(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Upcoming bills"
        verbose_name_plural = "Upcoming bills"

    def __str__(self):
        return self.title    
    
class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "User Feedback"
        verbose_name_plural = "Users Feedback"

    def __str__(self):
        return f"{self.user.username} - Feedback"   
    
# class SystemLog(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     action = models.CharField(max_length=255)
#     created_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         verbose_name = "System Logs"
#         verbose_name_plural = "System Logs"

#     def __str__(self):
#         return f"{self.user.username} - {self.action}"    

class SystemLog(models.Model):

    ACTION_TYPE = (
    ('expense_add', 'Expense Added'),
    ('expense_delete', 'Expense Deleted'),
    ('expense_edit', 'Expense Edited'),
    ('budget_set', 'Budget Set'),
)

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    action = models.CharField(max_length=255)

    action_type = models.CharField(
    max_length=50,
    choices=ACTION_TYPE,
    default='expense_add', 
    null=True,
    blank=True
)

    amount = models.IntegerField(null=True, blank=True)

    expense = models.ForeignKey(
        'Expense',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    category_name = models.CharField(max_length=100, null=True, blank=True)
    expense_date = models.DateField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "System Logs"
        verbose_name_plural = "System Logs"

    def __str__(self):
        return f"{self.user.username} - {self.action}"


class Notification(models.Model):
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Notifications"
        verbose_name_plural = "Notifications"

    def __str__(self):
        return self.message    