from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import *
from .models import *
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from .models import Expense, Budget
from .forms import ExpenseForm, BudgetForm
from datetime import datetime
from django.db.models import Sum
from django.db.models.functions import TruncDay
from django.contrib.auth import login
import json
from .forms import RegisterForm
from calendar import month_name
from django.core.paginator import Paginator
from django.http import HttpResponse
import openpyxl
from .models import Category
from .models import UpcomingBill
from .forms import UpcomingBillForm
from django.utils import timezone
from django.utils.timezone import now
from datetime import timedelta
from datetime import date
from django.contrib import messages
from .models import Feedback
from .models import SystemLog
from .models import Notification

    # ===============================
    # Register User
    # ===============================



def register(request):
        if request.method == "POST":
            form = RegisterForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('login')
        else:
            form = RegisterForm()

        return render(request, 'register.html', {'form': form})
    # ===============================
    # Dashboard
    # ===============================
    # ===============================
    # Dashboard
    # ===============================
# @login_required
# def dashboard(request):

#         now = datetime.now()
#         today = timezone.now().date()

#         year = now.year

# # OPTIONAL (if year comes from URL)
#         selected_year = request.GET.get('year')
#         if selected_year:
#          year = int(selected_year)

#         # Get selected month
#         selected_month = request.GET.get('month')

#         if selected_month:
#             month_number = int(selected_month)
#         else:
#             month_number = now.month

#         current_month = month_name[month_number]

#         # Month list
#         months = [(i, month_name[i]) for i in range(1, 13)]

#         # Base Query
#         expenses = Expense.objects.filter(
#             user=request.user,
#             date__month=month_number,
#             date__year=year 
#         )

#         # Search
#         search_query = request.GET.get('search')
#         if search_query:
#             expenses = expenses.filter(description__icontains=search_query)

#         # Category filter
#         category_filter = request.GET.get('category')
#         if category_filter:
#             expenses = expenses.filter(category_id=category_filter)

#         expenses = expenses.order_by('-date')

#         # Pagination
#         paginator = Paginator(expenses, 5)
#         page_number = request.GET.get('page')
#         page_obj = paginator.get_page(page_number)

#         # Total expense
#         total_expense = expenses.aggregate(Sum('amount'))['amount__sum'] or 0

#         # Budget
#         # selected_year = request.GET.get('year')

#         # if selected_year:
#         #    year = int(selected_year)
#         # else:
#         #    year = now.year
#         budget = Budget.objects.filter(
#             user=request.user,
#             month=month_number,
#             year=year
#         ).first()

#         remaining = None
#         if budget:
#             remaining = budget.amount - total_expense
            
#         budget_percent = None

#         if budget and budget.amount > 0:
#           budget_percent = int((total_expense / budget.amount) * 100)     
          
#         if budget_percent is not None and budget_percent >= 100:
#          message = f"{request.user.username} exceeded monthly budget"

#          if not Notification.objects.filter(message=message).exists():
#              Notification.objects.create(message=message)
              


#         # Upcoming Bills Count
#         upcoming_bills_count = UpcomingBill.objects.filter(
#             user=request.user,
#             due_date__gte=today,
#             is_paid=False
#         ).count()

#         # Category summary
#         category_data = (
#             expenses.values('category__name')
#             .annotate(total=Sum('amount'))
#         )

#         categories = [item['category__name'] for item in category_data]
#         amounts = [float(item['total']) for item in category_data]

#         # Daily trend
#         daily_data = (
#             expenses
#             .annotate(day=TruncDay('date'))
#             .values('day')
#             .annotate(total=Sum('amount'))
#             .order_by('day')
#         )

#         days = [item['day'].strftime('%d') for item in daily_data]
#         daily_totals = [float(item['total']) for item in daily_data]

#         categories_list = Category.objects.filter(is_active=True)

#         # Upcoming Bills list
#         upcoming_bills = UpcomingBill.objects.filter(
#             user=request.user,
#             is_paid=False,
#             due_date__gte=today
#         ).order_by('due_date')
        
#     # Bills due within 3 days
#         due_soon_bills = UpcomingBill.objects.filter(
#     user=request.user,
#     is_paid=False,
#     due_date__lte=today + timedelta(days=3),
#     due_date__gte=today
# )

#         due_soon_count = due_soon_bills.count()    

#         context = {
#             'expenses': page_obj,
#             'page_obj': page_obj,
#             'total_expense': total_expense,
#             'budget': budget,
#             'remaining': remaining,
#             'current_month': current_month,
#             'categories': json.dumps(categories),
#             'amounts': json.dumps(amounts),
#             'days': json.dumps(days),
#             'daily_totals': json.dumps(daily_totals),
#             'months': months,
#             'selected_month': month_number,
#             'search_query': search_query,
#             'category_filter': category_filter,
#             'categories_list': categories_list,
#             'upcoming_bills': upcoming_bills,
#             'upcoming_bills_count': upcoming_bills_count,
#             'budget_percent': budget_percent,
#             'due_soon_count': due_soon_count,
#         }

#         return render(request, 'dashboard.html', context)

@login_required
def dashboard(request):

    today = timezone.now().date()
    now = datetime.now()

    # ✅ YEAR (ONLY DEFINE ONCE)
    selected_year = request.GET.get('year')
    year = int(selected_year) if selected_year else now.year

    # ✅ MONTH
    selected_month = request.GET.get('month')
    month_number = int(selected_month) if selected_month else now.month

    current_month = month_name[month_number]

    months = [(i, month_name[i]) for i in range(1, 13)]

    # ✅ FILTER EXPENSES BY MONTH + YEAR
    expenses = Expense.objects.filter(
        user=request.user,
        date__month=month_number,
        date__year=year
    )

    # SEARCH
    search_query = request.GET.get('search')
    if search_query:
        expenses = expenses.filter(description__icontains=search_query)

    # CATEGORY FILTER
    category_filter = request.GET.get('category')
    if category_filter:
        expenses = expenses.filter(category_id=category_filter)

    expenses = expenses.order_by('-id')

    # PAGINATION
    paginator = Paginator(expenses, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # TOTAL
    total_expense = expenses.aggregate(Sum('amount'))['amount__sum'] or 0

    # ✅ BUDGET (same month/year)
    budget = Budget.objects.filter(
        user=request.user,
        month=month_number,
        year=year
    ).first()

    remaining = None
    if budget:
        remaining = budget.amount - total_expense

    budget_percent = None
    if budget and budget.amount > 0:
        budget_percent = int((total_expense / budget.amount) * 100)

    # UPCOMING BILLS
    upcoming_bills_count = UpcomingBill.objects.filter(
        user=request.user,
        due_date__gte=today,
        is_paid=False
    ).count()

    # CATEGORY CHART
    category_data = (
        expenses.values('category__name')
        .annotate(total=Sum('amount'))
    )

    categories = [item['category__name'] for item in category_data]
    amounts = [float(item['total']) for item in category_data]

    # DAILY TREND
    daily_data = (
        expenses
        .annotate(day=TruncDay('date'))
        .values('day')
        .annotate(total=Sum('amount'))
        .order_by('day')
    )

    days = [item['day'].strftime('%d') for item in daily_data]
    daily_totals = [float(item['total']) for item in daily_data]

    categories_list = Category.objects.filter(is_active=True)

    # DUE SOON
    due_soon_count = UpcomingBill.objects.filter(
        user=request.user,
        is_paid=False,
        due_date__lte=today + timedelta(days=3),
        due_date__gte=today
    ).count()

    context = {
        'expenses': page_obj,
        'page_obj': page_obj,
        'total_expense': total_expense,
        'budget': budget,
        'remaining': remaining,
        'current_month': current_month,
        'categories': json.dumps(categories),
        'amounts': json.dumps(amounts),
        'days': json.dumps(days),
        'daily_totals': json.dumps(daily_totals),
        'months': months,
        'selected_month': month_number,
        'search_query': search_query,
        'category_filter': category_filter,
        'categories_list': categories_list,
        'upcoming_bills_count': upcoming_bills_count,
        'budget_percent': budget_percent,
        'due_soon_count': due_soon_count,
    }

    return render(request, 'dashboard.html', context)
    # ===============================
    # Add Expense
    # ===============================
def add_expense(request):

    categories = Category.objects.filter(is_active=True)

    if request.method == "POST":
        amount = int(request.POST.get("amount"))
        category_id = request.POST.get("category")
        description = request.POST.get("description")
        date = request.POST.get("date")
        receipt = request.FILES.get("receipt")

        category = Category.objects.get(id=category_id)

        # ✅ CREATE ONLY ONE EXPENSE
        expense = Expense.objects.create(
            user=request.user,
            amount=amount,
            category=category,
            description=description,
            date=date,
            receipt=receipt
        )

        # ✅ CREATE LOG
        SystemLog.objects.create(
            user=request.user,
            action="Expense Added",
            action_type='expense_add',
            amount=amount,
            expense=expense,
            category_name=category.name,
            expense_date=date
        )

        return redirect('dashboard')

    return render(request, "add_expense.html", {
        "categories": categories
    })

    # ===============================
    # Delete Expense
    # ===============================
@login_required
def delete_expense(request, id):

    expense = get_object_or_404(Expense, id=id, user=request.user)

    if request.method == "POST":

        # ✅ SAVE MONTH & YEAR BEFORE DELETE
        month = expense.date.month
        year = expense.date.year

        # ✅ LOG (already correct)
        SystemLog.objects.create(
            user=request.user,
            action="Expense Deleted",
            action_type='expense_delete',
            amount=expense.amount,
            category_name=expense.category.name,
            expense_date=expense.date
        )

        expense.delete()

        # ✅ REDIRECT WITH MONTH + YEAR
        return redirect(f'/dashboard/?month={month}&year={year}')

    return redirect('dashboard')


    # ===============================
    # Set Budget
    # ===============================
@login_required
def set_budget(request):

    if request.method == "POST":
        form = BudgetForm(request.POST)

        if form.is_valid():
            month = form.cleaned_data["month"]
            year = form.cleaned_data["year"]
            amount = form.cleaned_data["amount"]

            try:
                budget = Budget.objects.get(
                    user=request.user,
                    month=month,
                    year=year
                )

                budget.amount = amount
                budget.save()
                SystemLog.objects.create(
    user=request.user,
    action=f"Budget set for {month_name[month]} {year}",
    action_type='budget_set',
    amount=amount
)

            except Budget.DoesNotExist:

                Budget.objects.create(
                    user=request.user,
                    month=month,
                    year=year,
                    amount=amount
                )

            return redirect("dashboard")

    else:
        form = BudgetForm()

    return render(request, "set_budget.html", {"form": form})
    # ===============================
    # Edit Expense
    # ===============================
@login_required
def edit_expense(request, id):
    expense = get_object_or_404(Expense, id=id, user=request.user)
    categories = Category.objects.filter(is_active=True)

    if request.method == 'POST':

        # ✅ STORE OLD VALUES
        old_amount = expense.amount
        old_category = expense.category.name
        old_date = expense.date   # ✅ ADD THIS LINE

        # ✅ UPDATE VALUES
        new_amount = int(request.POST.get('amount'))
        new_category_id = request.POST.get('category')
        new_date = request.POST.get('date')

        expense.amount = new_amount
        expense.description = request.POST.get('description')
        expense.date = datetime.strptime(request.POST.get('date'), "%Y-%m-%d").date()
        expense.category = Category.objects.get(id=new_category_id)

        expense.save()

        # ✅ NEW VALUES AFTER SAVE
        new_category = expense.category.name


        # ✅ BUILD MESSAGE (STRICT LOGIC)
        if old_category != new_category and old_amount != new_amount:
            action_text = f"Updated expense: {old_category} → {new_category}, ₹{old_amount} → ₹{new_amount}"

        elif old_category != new_category:
            action_text = f"Changed category from {old_category} to {new_category}"

        elif old_amount != new_amount:
            action_text = f"Updated {old_category} expense: ₹{old_amount} → ₹{new_amount}"

        elif old_date != new_date:
            action_text = f"Changed date for {old_category} expense: {old_date} → {new_date}"

        else:
            action_text = f"Edited {old_category} expense"

        if old_amount != new_amount:
          difference = new_amount - old_amount
        else:
          difference = new_amount 

        # ✅ SAVE LOG (CORRECT INDENTATION)
        # ✅ SAVE LOG (IMPORTANT CHANGE HERE)
        SystemLog.objects.create(
    user=request.user,
    action=action_text,
    action_type='expense_edit',
    amount=difference,   # 🔥 THIS IS KEY CHANGE
    category_name=new_category,
    expense_date=expense.date
)
        return redirect(f'/dashboard/?month={expense.date.month}&year={expense.date.year}')

    return render(request, 'edit_expense.html', {
        'expense': expense,
        'categories': categories
    })

@login_required
def export_expenses_excel(request):
        expenses = Expense.objects.filter(user=request.user)

        workbook = openpyxl.Workbook()
        worksheet = workbook.active
        worksheet.title = "Expenses"

        # Correct Headers (matching your model)
        headers = ["Amount", "Category", "Description", "Date"]
        worksheet.append(headers)

        # Add Data Rows
        for expense in expenses:
            worksheet.append([
                expense.amount,
                expense.category.name,
                expense.description,
                expense.date.strftime("%Y-%m-%d")
            ])

        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename=expenses.xlsx'

        workbook.save(response)
        return response

@login_required
def export_page(request):

    expenses = Expense.objects.filter(
        user=request.user
    ).order_by('-id')   # ✅ THIS IS THE FIX
    return render(request, 'export_page.html', {
        'expenses': expenses
    })

@login_required
def add_bill(request):

    if request.method == 'POST':
        form = UpcomingBillForm(request.POST)

        if form.is_valid():
            bill = form.save(commit=False)
            bill.user = request.user
            bill.save()

            # ❌ REMOVE THIS LOG (IMPORTANT)
            # SystemLog.objects.create(...)

            return redirect('dashboard')
    else:
        form = UpcomingBillForm()

    return render(request, 'add_bill.html', {'form': form})

@login_required
def mark_bill_paid(request, bill_id):
        bill = UpcomingBill.objects.get(id=bill_id, user=request.user)
        bill.is_paid = True
        bill.save()
        SystemLog.objects.create(
        user=request.user,
        action=f"Marked bill '{bill.title}' as paid"
    )
        return redirect('dashboard')

@login_required
def upcoming_bills(request):
        today = date.today()

        bills = UpcomingBill.objects.filter(
            user=request.user,
            is_paid=False,
            due_date__gte=today
        ).order_by('due_date')

        return render(request, 'upcoming_bills.html', {'bills': bills})

@login_required
def convert_to_expense(request, bill_id):

    bill = get_object_or_404(UpcomingBill, id=bill_id, user=request.user)

    if request.method == "POST":

        category, created = Category.objects.get_or_create(
            name="Bills",
            defaults={"is_active": True}
        )

        expense = Expense.objects.create(
            user=request.user,
            amount=int(bill.amount),
            category=category,
            description=bill.title,
            date=bill.due_date
        )

        # ✅ ONLY LOG HERE
        SystemLog.objects.create(
            user=request.user,
            action=f"Converted bill '{bill.title}' to expense",
            action_type='expense_add',
            amount=int(bill.amount),
            expense=expense,
            category_name=category.name,
            expense_date=bill.due_date
        )

        bill.delete()

        messages.success(request, "Bill converted to expense successfully.")

    return redirect('upcoming_bills')

def upcoming_bills(request):
        bills = UpcomingBill.objects.filter(user=request.user)

        for bill in bills:
            bill.days_left = (bill.due_date - date.today()).days

        return render(request, "upcoming_bills.html", {"bills": bills})
@login_required
def submit_feedback(request):
    if request.method == "POST":
        message = request.POST.get("message")

        Feedback.objects.create(
            user=request.user,
            message=message
        )

        Notification.objects.create(
            message=f"New feedback from {request.user.username}"
        )

        messages.success(request, "Feedback submitted successfully.")

        return redirect("dashboard")

    return render(request, "feedback.html")
# @staff_member_required
# def admin_notifications(request):

#     today = date.today()

#     # 1️⃣ Users who exceeded their budget
#     exceeded_users = 0

#     budgets = Budget.objects.all()

#     for budget in budgets:
#         total = Expense.objects.filter(
#             user=budget.user,
#             date__month=budget.month,
#             date__year=budget.year
#         ).aggregate(Sum('amount'))['amount__sum'] or 0

#         if total > budget.amount:
#             exceeded_users += 1

#     # 2️⃣ Overdue bills
#     overdue_bills = UpcomingBill.objects.filter(
#         is_paid=False,
#         due_date__lt=today
#     ).count()

#     # 3️⃣ New feedback
#     new_feedback = Feedback.objects.count()

#     context = {
#         "exceeded_users": exceeded_users,
#         "overdue_bills": overdue_bills,
#         "new_feedback": new_feedback
#     }

#     return render(request, "admin_notifications.html", context)

@api_view(['GET'])
def api_categories(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def api_expenses(request):
    expenses = Expense.objects.all()
    serializer = ExpenseSerializer(expenses, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def api_budgets(request):
    budgets = Budget.objects.all()
    serializer = BudgetSerializer(budgets, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def api_bills(request):
    bills = UpcomingBill.objects.all()
    serializer = UpcomingBillSerializer(bills, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def api_feedbacks(request):
    feedbacks = Feedback.objects.all()
    serializer = FeedbackSerializer(feedbacks, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def api_logs(request):
    logs = SystemLog.objects.all()
    serializer = SystemLogSerializer(logs, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def api_notifications(request):
    notifications = Notification.objects.all()
    serializer = NotificationSerializer(notifications, many=True)
    return Response(serializer.data)    


# @login_required
# def activity_feed(request):

#     now = datetime.now()
#     selected_month = request.GET.get('month')

#     if selected_month == "all":
#         logs = SystemLog.objects.filter(user=request.user).order_by('-created_at')
#         month_number = "all"
#     else:
#         month_number = int(selected_month) if selected_month else now.month

#         logs = SystemLog.objects.filter(
#             user=request.user,
#             created_at__month=month_number,
#             created_at__year=now.year
#         ).order_by('-created_at')

#     # -------- GET BUDGET --------
#     budget = None
#     if month_number != "all":
#         budget = Budget.objects.filter(
#             user=request.user,
#             month=month_number,
#             year=now.year
#         ).first()

#     # -------- GET TOTAL EXPENSE --------
#     total_expense = 0

#     if budget:
#         total_expense = Expense.objects.filter(
#             user=request.user,
#             date__month=budget.month,
#             date__year=budget.year
#         ).aggregate(Sum('amount'))['amount__sum'] or 0

#     # -------- FINAL REMAINING --------
#     remaining = budget.amount - total_expense if budget else 0

#     # -------- PREPARE LOGS --------
#     logs_with_balance = []

    

#     for log in logs:
#         logs_with_balance.append({
#             'log': log,
#             'balance': remaining,
#             'abs_amount': abs(log.amount or 0)
#         })

#     months = [(i, month_name[i]) for i in range(1, 13)]

#     return render(request, 'activity_feed.html', {
#         'logs_with_balance': logs_with_balance,
#         'months': months,
#         'selected_month': selected_month
#     })

@login_required
def activity_feed(request):

    now = datetime.now()

    selected_month = request.GET.get('month') or 'all'
    selected_year = request.GET.get('year')

    year = int(selected_year) if selected_year else now.year

    if selected_month == "all":
        logs = SystemLog.objects.filter(
            user=request.user
        ).order_by('-created_at')
        month_number = "all"
    else:
        month_number = int(selected_month) if selected_month else now.month

        logs = SystemLog.objects.filter(
    user=request.user,
    action_type__isnull=False   # ✅ ignore incomplete logs
).filter(
    Q(expense_date__isnull=False,
  expense_date__month=month_number,
  expense_date__year=year)|
    Q(action_type='budget_set', created_at__month=month_number, created_at__year=year)
).order_by('-created_at')

    # ✅ GET BUDGET (CORRECT YEAR + MONTH)
    budget = None
    if month_number != "all":
        budget = Budget.objects.filter(
            user=request.user,
            month=month_number,
            year=year
        ).first()

    # ✅ TOTAL EXPENSE
    total_expense = 0
    if budget:
        total_expense = Expense.objects.filter(
            user=request.user,
            date__month=budget.month,
            date__year=budget.year
        ).aggregate(Sum('amount'))['amount__sum'] or 0

    # ✅ REMAINING
    remaining = budget.amount - total_expense if budget else 0

    logs_with_balance = []

    for log in logs:
        logs_with_balance.append({
            'log': log,
            'balance': remaining,
            'abs_amount': abs(log.amount or 0)
        })

    months = [(i, month_name[i]) for i in range(1, 13)]

    return render(request, 'activity_feed.html', {
        'logs_with_balance': logs_with_balance,
        'months': months,
        'selected_month': selected_month
    })

@login_required
def delete_log(request, id):

    try:
        log = SystemLog.objects.get(id=id, user=request.user)
    except SystemLog.DoesNotExist:
        return redirect(request.META.get('HTTP_REFERER', 'activity'))

    if request.method == "POST":

        # ✅ DELETE RELATED EXPENSE ALSO (ONLY IF EXISTS)
        if log.expense:
            log.expense.delete()

        log.delete()

    return redirect(request.META.get('HTTP_REFERER', 'activity'))