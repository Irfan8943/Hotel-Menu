from django.shortcuts import render, redirect

from menu_app import models
from menu_app.forms import MenuForm
from menu_app.models import Menu


# Create your views here.

def Menu_add(request):
    form = MenuForm()
    if request.method == 'POST':
        form1 = MenuForm(request.POST)

        if form1.is_valid():
            form1.save()


    return render(request, 'Menu.html', {'form': form})

def View_menu(request):
    data = Menu.objects.all()
    return render(request,'View.html',{'data':data})

def delete_data(request,id):
    data = Menu.objects.get(id = id)
    data.delete()
    return redirect("View_menu")

def update_data(request,id):
    data = Menu.objects.get(id = id)
    form = MenuForm(instance=data)
    if request.method == 'POST':
        form1 = MenuForm(request.POST, instance=data)
        if form1.is_valid():
            form1.save()
            return redirect("View_menu")
    return render(request, 'Update.html', {'data': form})

def index(request):
    return render(request,'index.html')

def Dashboard(request):
    return  render(request, 'Dashboard.html')


