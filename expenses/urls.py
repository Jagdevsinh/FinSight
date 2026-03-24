from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('add/', views.add_expense, name='add_expense'),
    path('delete/<int:id>/', views.delete_expense, name='delete_expense'),
    path('set-budget/', views.set_budget, name='set_budget'),
    path('edit/<int:id>/', views.edit_expense, name='edit_expense'),
    path('export-excel/', views.export_expenses_excel, name='export_excel'), 
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('export/', views.export_page, name='export_page'),
    path('add-expense/', views.add_expense, name='add_expense'),
    path('password-reset/',auth_views.PasswordResetView.as_view(template_name='password_reset.html'),name='password_reset'),
    path('password-reset/done/',auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'),name='password_reset_done'),
    path('reset/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'),name='password_reset_confirm'),
    path('reset/done/',auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'),name='password_reset_complete'),
    path('add-bill/', views.add_bill, name='add_bill'),
    path('mark-bill-paid/<int:bill_id>/', views.mark_bill_paid, name='mark_bill_paid'),
    path('bills/', views.upcoming_bills, name='upcoming_bills'),
    path('convert/<int:bill_id>/', views.convert_to_expense, name='convert_to_expense'),
    path('feedback/', views.submit_feedback, name='feedback'),
  
    path('activity/', views.activity_feed, name='activity'),
    path('delete-log/<int:id>/', views.delete_log, name='delete_log'),


path('api/categories/', views.api_categories),
path('api/expenses/', views.api_expenses),
path('api/budgets/', views.api_budgets),
path('api/bills/', views.api_bills),
path('api/feedbacks/', views.api_feedbacks),
path('api/logs/', views.api_logs),
path('api/notifications/', views.api_notifications),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)