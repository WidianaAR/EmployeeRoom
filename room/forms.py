from django import forms
from django.db.models import Sum
from .models import RoomOccupant, Room
from employee.models import Employee


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ("room_code", "name", "category")
        widgets = {
            "room_code": forms.TextInput(attrs={"class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "category": forms.Select(attrs={"class": "form-select"}),
        }


class RoomOccupantForm(forms.ModelForm):
    class Meta:
        model = RoomOccupant
        fields = ("room", "occupant_type", "employee", "guest_count")
        widgets = {
            "room": forms.Select(attrs={"class": "form-select"}),
            "occupant_type": forms.Select(attrs={"class": "form-select"}),
            "employee": forms.Select(attrs={"class": "form-select"}),
            "guest_count": forms.NumberInput(attrs={"class": "form-control"}),
        }

    def __init__(self, *args, room=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["employee"].required = False
        self.fields["guest_count"].required = False
        self.fields["employee"].queryset = Employee.objects.filter(is_active=True)

        if room:
            self.fields["room"].queryset = Room.objects.filter(id=room.id)
            self.fields["room"].initial = room
            self.fields["room"].disabled = True


