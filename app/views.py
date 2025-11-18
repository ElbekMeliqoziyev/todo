from django.shortcuts import render, redirect

from .models import Todo

def home(request):
    Data = Todo.objects.all()
    d = {'todos':Data}
    return render(request,'index.html',context=d)

def detail(request, id):

    data = Todo.objects.get(id=id)
    return render(request, 'detail.html', context={'todo':data})

def add(request):

    if request.method == "POST":
        print(request.POST)
        sarlavha = request.POST.get('title')
        batafsil = request.POST.get('decs')
        sta = request.POST.get('status') 
        Todo.objects.create(title=sarlavha, decs=batafsil, status= sta)
        return redirect('/')
    
    return render(request, 'create.html')
        
def edit(request,id):
    data = Todo.objects.get(id=id)

    if request.method == "POST":
        print(request.POST)
        sarlavha = request.POST.get('title')
        batafsil = request.POST.get('decs')
        sta = request.POST.get('status') 

        data.title = sarlavha
        data.decs = batafsil
        data.status = sta
        data.save()
        return redirect('/')
    
    return render(request, 'edit.html', context={"t":data})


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
