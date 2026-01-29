import os
from django.db import models
from django.contrib.auth.models import Group, Permission
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser,PermissionsMixin
from django.core.validators import MaxValueValidator, MinValueValidator, MinLengthValidator
from django.db.models import Sum

from employee.models import Employee
from hashids import Hashids
hashid = Hashids(salt='itci systems.', min_length=16)


class RoomCategory(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    capacity = models.SmallIntegerField(null=False, blank=False)
    information = models.CharField(max_length=200, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'room_category'

    def __str__(self):
        return str(self.name)


class Room(models.Model):
    room_code = models.CharField(max_length=50, null=True, blank=True)
    name = models.CharField(max_length=100, null=False, blank=False)
    category = models.ForeignKey(RoomCategory, on_delete=models.CASCADE, null=False, blank=False, related_name='rooms')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'room'

    def __str__(self):
        return str(self.name)

    @property
    def encrypt_id(self):
        return hashid.encode(self.pk)
    
    @property
    def occupant_count(self):
        guest_total = (self.roomoccupant_set.filter(occupant_type='guest').aggregate(total=Sum('guest_count'))['total'] or 0)
        active_employee_count = (self.roomoccupant_set.filter(occupant_type='employee', employee__is_active=True).count())
        return guest_total + active_employee_count

    @property
    def is_full(self):
        return self.occupant_count >= self.category.capacity


class RoomOccupant(models.Model):
    OCCUPANT_TYPE = (
        ('employee', 'Employee'),
        ('guest', 'Guest'),
    )

    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    occupant_type = models.CharField(max_length=10, choices=OCCUPANT_TYPE)
    employee = models.ForeignKey(Employee, null=True, blank=True, on_delete=models.CASCADE)
    guest_count = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'room_occupant'

    @property
    def encrypt_id(self):
        return hashid.encode(self.pk)