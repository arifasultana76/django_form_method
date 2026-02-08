from django.shortcuts import render,redirect
from myapp.forms import *

# Create your views here.


def home(request):
    return render(request,'home.html')



def department_list(request):
    dept = DepartmentModel.objects.all()

    return render(request,'department/department_list.html',{'dept':dept})


def add_dept(request):
    if request.method=="POST":
       dept_form = DepartmentForm(request.POST)

       if dept_form.is_valid():
           dept_form.save()
           return redirect('department_list')
    else:
        dept_form=DepartmentForm()


    context ={
        'dept': dept_form
    }
   
    
    return render(request,'department/add_dept.html',context)


def edit_dept(request,id):

    dept = DepartmentModel.objects.get(id=id)
    if request.method=="POST":
       dept_form = DepartmentForm(request.POST,instance=dept)

       if dept_form.is_valid():
           dept_form.save()
           return redirect('department_list')
    else:
        dept_form=DepartmentForm(instance=dept)

    context ={
        'dept': dept_form
    }
   
    
    return render(request,'department/add_dept.html',context)


def delete_dept(request,id):
    
    DepartmentModel.objects.get(id=id).delete()

    return redirect('department_list')

def info_list(request):
    info_form = InfoModel.objects.all()

    return render(request,'info/info_list.html',{'info_form':info_form})




def add_info(request):
    if request.method=="POST":
       info_form = InfoForm(request.POST)

       if info_form.is_valid():
           info_form.save()
           return redirect('info_list')
    else:
        info_form=InfoForm()

    context ={
        'info_form': info_form
    }
    
    return render(request,'info/add_info.html',context)



def edit_info(request,id):

    info_form = InfoModel.objects.get(id=id)
    if request.method=="POST":
       info_form = InfoForm(request.POST,instance=info_form)

       if info_form.is_valid():
           info_form.save()
           return redirect('info_list')
    else:
        info_form=InfoForm(instance=info_form)

    context ={
        'info_form': info_form
    }
   
    
    return render(request,'info/add_info.html',context)



def delete_info(request,id):
    
    InfoModel.objects.get(id=id).delete()

    return redirect('info_list')
