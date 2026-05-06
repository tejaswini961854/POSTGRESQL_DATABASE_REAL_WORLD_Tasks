from django.shortcuts import render, redirect
from .models import Employee

def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee_list.html', {'employees': employees})

def add_employee(request):
    if request.method == 'POST':
        emp_name = request.POST.get('name')
        emp_email = request.POST.get('email')
        emp_role = request.POST.get('role')
        emp_department = request.POST.get('department')
        Employee.objects.create(name=emp_name, email=emp_email, role=emp_role, department=emp_department)
        return redirect('employee_list')
    return render(request, 'add_employee.html')
