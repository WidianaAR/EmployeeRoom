import os
from django.db import models
from django.contrib.auth.models import Group, Permission
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser,PermissionsMixin
from django.core.validators import MaxValueValidator, MinValueValidator, MinLengthValidator

from hashids import Hashids
hashid = Hashids(salt='itci systems.', min_length=16)


class EmployeeDepartment(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    information = models.CharField(max_length=200, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'employee_department'

    def __str__(self):
        return str(self.name)


class Employee(models.Model):
    employee_no = models.IntegerField(null=False, blank=False)
    name = models.CharField(max_length=100, null=False, blank=False)
    department = models.ForeignKey(EmployeeDepartment, on_delete=models.CASCADE, null=True, blank=True, related_name='employees')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'employee'

    def __str__(self):
        return str(self.name)

    @property
    def encrypt_id(self):
        return hashid.encode(self.pk)
    
    @property
    def room(self):
        occ = self.roomoccupant_set.filter(occupant_type="employee").select_related("room").first()
        return occ.room if occ else None