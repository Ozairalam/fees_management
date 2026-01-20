"""
Core views for home page, authentication, and dashboard.
Handles public home page, staff-only login, and protected dashboard.
"""
from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import TemplateView
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.db.models import Sum, Count

from students.models import Student
from fees.models import FeePayment


class HomeView(TemplateView):
    """Public home page with welcome message and login button."""
    template_name = 'home.html'


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Mixin to require staff/superuser access."""
    
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser


class CustomLoginView(View):
    """Custom login view for staff/superuser only."""
    template_name = 'login.html'

    def get(self, request):
        # Redirect if already logged in
        if request.user.is_authenticated and (request.user.is_staff or request.user.is_superuser):
            return redirect('dashboard')
        return render(request, self.template_name)

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, 'Please enter both username and password.')
            return render(request, self.template_name)

        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Check if user is staff or superuser
            if user.is_staff or user.is_superuser:
                login(request, user)
                messages.success(request, f'Welcome back, {user.get_full_name() or user.username}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Access denied. Only administrators can log in.')
        else:
            messages.error(request, 'Invalid username or password.')

        return render(request, self.template_name)


class DashboardView(StaffRequiredMixin, TemplateView):
    """Protected dashboard view with statistics."""
    template_name = 'dashboard/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get statistics
        total_students = Student.objects.count()
        
        # Calculate total fees and collected fees
        fees_aggregate = Student.objects.aggregate(
            total_fees=Sum('total_fees')
        )
        total_fees = fees_aggregate['total_fees'] or 0
        
        fees_collected = FeePayment.objects.aggregate(
            total=Sum('amount_paid')
        )['total'] or 0
        
        pending_fees = total_fees - fees_collected
        
        # Get recent payments (last 10)
        recent_payments = FeePayment.objects.select_related('student').order_by('-created_at')[:10]
        
        context.update({
            'total_students': total_students,
            'total_fees': total_fees,
            'fees_collected': fees_collected,
            'pending_fees': pending_fees,
            'recent_payments': recent_payments,
        })
        
        return context


def logout_view(request):
    """Logout user and redirect to home."""
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')
