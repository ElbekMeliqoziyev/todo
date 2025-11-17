from django.shortcuts import render, redirect

from .models import Todo

def home(request):
    Data = Todo.objects.all()
    d = {'todos':Data}
    return render(request,'index.html',context=d)

def delete(request,id):
    try:
        todo = Todo.objects.get(id=id)
    except:
        return render(request, 'delete.html',{'message':"Bunday topshiriq mavjud emas"})
    
    if request.method == "POST":
        todo.delete()
        return redirect('')
