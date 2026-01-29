from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Prefetch
from django.http import JsonResponse
from django.template.loader import render_to_string

from room.forms import RoomForm, RoomOccupantForm
from utils.utils import decoding_id
from .models import Room, RoomOccupant


@login_required(login_url='/login/')
def room_list(request):
    rooms = Room.objects.select_related("category").prefetch_related(Prefetch("roomoccupant_set", queryset=RoomOccupant.objects.select_related("employee")))
    return render(request, "room_list.html", {"rooms": rooms})


@login_required(login_url='/login/')
def room_add(request):
    if request.method == "POST":
        room_form = RoomForm(request.POST)

        if room_form.is_valid():
            room_form.save()
            messages.add_message(request, messages.SUCCESS, 'Berhasil menambahkan data karyawan')
            return redirect('/room/')
        else:
            messages.add_message(request, messages.ERROR , 'Gagal menambahkan data karyawan')
            context = {
                'title':"Tambah",
                "room_form": room_form,
            }

            return render(request,'room_form.html',context)
    else:
        room_form = RoomForm()
        context = {
            'title': "Tambah",
            "form": room_form,
        }

        return render(request,'room_form.html',context)
    

@login_required(login_url='/login/')
def room_update(request, status, id):
    pk = decoding_id(id)
    title = "Edit Room"
    room = Room.objects.filter(id=pk).first()

    if not room:
        messages.error(request, "Room not found.")
        return redirect("/room/")

    if request.method == "POST":
        form = RoomForm(request.POST, instance=room)

        if form.is_valid():
            emp = form.save()
            messages.success(
                request,
                f"Room {emp.name} successfully updated."
            )
            return redirect("/room/")
        else:
            messages.error(
                request,
                "Failed to update room. Please check the form."
            )

        return render(
            request,
            "room_form.html",
            {
                'title': "Ubah",
                "form": form,
            }
        )
    
    if request.method == "GET":
        if status == "edit":
            form = RoomForm(instance=room)
            return render(
                request,
                "room_form.html",
                {
                    "title": title,
                    "form": form,
                }
            )

        elif status == "delete":
            messages.warning(
                request,
                f"Room {room.name} successfully deleted."
            )
            room.delete()
            return redirect("/room/")


def occupant_form(request, room_id):
    pk = decoding_id(room_id)
    room = Room.objects.filter(id=pk).first()

    if request.method == "POST":
        form = RoomOccupantForm(request.POST, room=room)
        if form.is_valid():
            occupant = form.save(commit=False)
            occupant.room = room
            occupant.save()
            return JsonResponse({"success": True})

        return JsonResponse({
            "success": False,
            "html": render_to_string(
                "occupant_form.html",
                {"form": form, "room": room},
                request=request
            )
        })

    form = RoomOccupantForm(room=room)
    return render(request, "occupant_form.html", {
        "form": form,
        "room": room,
    })


@login_required(login_url='/login/')
def occupant_delete(request, id):
    id = decoding_id(id)
    occupant = RoomOccupant.objects.filter(id=id).first()
    occupant.delete()
    messages.success(request, "Penghuni berhasil dihapus.")

    return redirect("/room/")
