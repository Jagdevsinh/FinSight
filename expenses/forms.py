from django import forms
from .models import Expense, Category
from .models import Budget
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from datetime import datetime

from datetime import date
from .models import UpcomingBill


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['amount', 'category', 'description', 'date', 'receipt']

        widgets = {
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter amount'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'description': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Optional description'
            }),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.filter(is_active=True)

class BudgetForm(forms.ModelForm):
    class Meta:
        model = Budget
        fields = ['month', 'year', 'amount']

        widgets = {
            'month': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 12,
                'placeholder': 'Enter month (1-12)'
            }),
            'year': forms.NumberInput(attrs={
                'class': 'form-control',
                'value': datetime.now().year
            }),
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter budget amount'
            }),
        }   

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=100, required=True)

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'email',
            'password1',
            'password2'
        ]        

class UpcomingBillForm(forms.ModelForm):
    class Meta:
        model = UpcomingBill
        fields = ['title', 'amount', 'due_date']
        widgets = {
            'amount': forms.NumberInput(attrs={
                'min': 0,
                'step': '1',
                'placeholder': 'Enter amount'
            }),
            'due_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'min': date.today().strftime('%Y-%m-%d')
                }
            )
        }

    def clean_due_date(self):
        due_date = self.cleaned_data['due_date']
        if due_date <= date.today():
            raise forms.ValidationError(
                "Due date must be after today."
            )
        return due_date    