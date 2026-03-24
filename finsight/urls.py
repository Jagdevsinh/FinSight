from django.urls import path, include
from django.shortcuts import redirect
from django.contrib import admin
urlpatterns = [
    path('baton/', include('baton.urls')),
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('login'), name='home'),
    path('', include('expenses.urls')),
]