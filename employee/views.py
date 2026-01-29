from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render, redirect
from django.contrib import messages

from employee.forms import EmployeeForm
from room.models import RoomOccupant
from utils.utils import decoding_id
from .models import Employee


@login_required(login_url='/login/')
def employee_list(request):
    employees = Employee.objects.select_related("department")
    context = { "employees": employees }
    return render(request, "employee_list.html", context)


@login_required(login_url='/login/')
def employee_add(request):
    if request.method == "POST":
        employee_form = EmployeeForm(request.POST)

        if employee_form.is_valid():
            employee_form.save()
            messages.add_message(request, messages.SUCCESS, 'Berhasil menambahkan data karyawan')
            return redirect('/employee/')
        else:
            messages.add_message(request, messages.ERROR , 'Gagal menambahkan data karyawan')
            context = {
                'title':"Tambah",
                'form':employee_form,
            }

            return render(request,'employee_form.html',context)
    else:
        employee_form = EmployeeForm()
        context = {
            'title': "Tambah",
            'form':employee_form,
        }

        return render(request,'employee_form.html',context)
    

@login_required(login_url='/login/')
def employee_update(request, status, id):
    pk = decoding_id(id)
    title = "Edit Employee"
    employee = Employee.objects.filter(id=pk).first()

    if not employee:
        messages.error(request, "Employee not found.")
        return redirect("/employee/")

    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            emp = form.save()

            if not emp.is_active:
                RoomOccupant.objects.filter(
                    occupant_type="employee",
                    employee=emp
                ).delete()

            messages.success(
                request,
                f"Employee {emp.name} successfully updated."
            )
            return redirect("/employee/")

        messages.error(
            request,
            "Failed to update employee. Please check the form."
        )

        return render(
            request,
            "employee_form.html",
            {
                "title": "Ubah",
                "form": form,
            }
        )

    if request.method == "GET":
        if status == "edit":
            form = EmployeeForm(instance=employee)
            return render(
                request,
                "employee_form.html",
                {
                    "title": title,
                    "form": form,
                }
            )

        elif status == "delete":
            messages.warning(
                request,
                f"Employee {employee.name} successfully deleted."
            )

            RoomOccupant.objects.filter(occupant_type="employee", employee=employee).delete()
            employee.delete()
            return redirect("/employee/")

