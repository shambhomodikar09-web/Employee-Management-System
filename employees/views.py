from django.shortcuts import get_object_or_404, redirect, render
from django import forms
from django.contrib import messages

from .models import Employee


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'email', 'phone', 'department', 'salary', 'joining_date']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Employee name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'name@example.com'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Phone number'}),
            'department': forms.TextInput(attrs={'placeholder': 'Department'}),
            'salary': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}),
            'joining_date': forms.DateInput(attrs={'type': 'date'}),
        }


def home(request):
    employees = Employee.objects.all()
    query = request.GET.get('q', '').strip()
    if query:
        employees = employees.filter(name__icontains=query) | employees.filter(
            department__icontains=query
        )
    return render(request, 'employees/home.html', {'employees': employees, 'query': query})


def employee_add(request):
    form = EmployeeForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Employee added successfully.')
        return redirect('home')
    return render(request, 'employees/form.html', {'form': form, 'title': 'Add Employee'})


def employee_edit(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    form = EmployeeForm(request.POST or None, instance=employee)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Employee updated successfully.')
        return redirect('home')
    return render(request, 'employees/form.html', {'form': form, 'title': 'Edit Employee'})


def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        messages.success(request, 'Employee deleted successfully.')
        return redirect('home')
    return render(request, 'employees/delete.html', {'employee': employee})
