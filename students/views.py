"""
Views for student management.
Handles CRUD operations for students.
"""
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Student
from .forms import StudentForm


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Mixin to require staff/superuser access."""
    
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser


class StudentListView(StaffRequiredMixin, ListView):
    """List all students with pagination."""
    model = Student
    template_name = 'dashboard/students/student_list.html'
    context_object_name = 'students'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(name__icontains=search) | queryset.filter(roll_number__icontains=search)
        return queryset


class StudentCreateView(StaffRequiredMixin, CreateView):
    """Create a new student."""
    model = Student
    form_class = StudentForm
    template_name = 'dashboard/students/student_form.html'
    success_url = reverse_lazy('student_list')

    def form_valid(self, form):
        messages.success(self.request, 'Student added successfully!')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Add New Student'
        context['button_text'] = 'Add Student'
        return context


class StudentUpdateView(StaffRequiredMixin, UpdateView):
    """Edit an existing student."""
    model = Student
    form_class = StudentForm
    template_name = 'dashboard/students/student_form.html'
    success_url = reverse_lazy('student_list')

    def form_valid(self, form):
        messages.success(self.request, 'Student updated successfully!')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Edit Student'
        context['button_text'] = 'Update Student'
        return context


class StudentDeleteView(StaffRequiredMixin, DeleteView):
    """Delete a student."""
    model = Student
    template_name = 'dashboard/students/student_confirm_delete.html'
    success_url = reverse_lazy('student_list')

    def form_valid(self, form):
        messages.success(self.request, 'Student deleted successfully!')
        return super().form_valid(form)
