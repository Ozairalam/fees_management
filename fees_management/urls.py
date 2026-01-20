"""
URL configuration for fees_management project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django admin (not used but available for superuser model management if needed)
    path('admin/', admin.site.urls),
    
    # Core app (home, login, dashboard)
    path('', include('core.urls')),
    
    # Students app
    path('dashboard/', include('students.urls')),
    
    # Fees app
    path('dashboard/', include('fees.urls')),
]
