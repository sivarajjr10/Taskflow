from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

admin.site.site_header = "TaskFlow Administration"
admin.site.site_title = "TaskFlow Admin Portal"
admin.site.index_title = "Welcome to TaskFlow Admin"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('login')),
    path('tasks/', include('tasks.urls')),
    path('subscription/', include('subscriptions.urls')),
    path('', include('useraccounts.urls')),
]