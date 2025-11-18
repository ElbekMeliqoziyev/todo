from django.shortcuts import render, redirect

from .models import Todo

def home(request):
    Data = Todo.objects.all()
    d = {'todos':Data}
    return render(request,'index.html',context=d)

def add(request):

    if request.method == "POST":
        print(request.method)
        sarlavha = request.POST.get('title')
        batafsil = request.POST.get('desc')
        sta = request.POST.get('status') 
        Todo.objects.create(title=sarlavha, desc=batafsil, status= sta)
        return redirect('/')
    
    return render(request, 'create.html')
        

def delete(request,id):
    try:
        todo = Todo.objects.get(id=id)
    except:
        return render(request, 'delete.html',context={'message':"Bunday topshiriq mavjud emas"})
    print(todo)
     
    if request.method == "POST":
        todo.delete()   
        return redirect('/')
    
    return render(request,'delete.html',{'todo':todo})
