"""
Views for fee payment management.
Handles recording and listing payments.
"""
from django.views.generic import ListView, CreateView, DetailView
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import FeePayment
from .forms import FeePaymentForm


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Mixin to require staff/superuser access."""
    
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser


class PaymentListView(StaffRequiredMixin, ListView):
    """List all fee payments with pagination."""
    model = FeePayment
    template_name = 'dashboard/fees/payment_list.html'
    context_object_name = 'payments'
    paginate_by = 15

    def get_queryset(self):
        queryset = super().get_queryset().select_related('student')
        student_id = self.request.GET.get('student')
        if student_id:
            queryset = queryset.filter(student_id=student_id)
        return queryset


class PaymentCreateView(StaffRequiredMixin, CreateView):
    """Record a new fee payment."""
    model = FeePayment
    form_class = FeePaymentForm
    template_name = 'dashboard/fees/payment_form.html'
    success_url = reverse_lazy('payment_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        student = form.instance.student
        messages.success(
            self.request, 
            f'Payment of ₹{form.instance.amount_paid} recorded for {student.name}. '
            f'Pending balance: ₹{student.pending_fees}'
        )
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Record New Payment'
        return context


class PaymentDetailView(StaffRequiredMixin, DetailView):
    """View payment details."""
    model = FeePayment
    template_name = 'dashboard/fees/payment_detail.html'
    context_object_name = 'payment'
