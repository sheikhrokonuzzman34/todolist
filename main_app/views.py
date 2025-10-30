from django.shortcuts import render
from main_app.models import TodolistItem


# Create your views here.

def todolist_view(request):
    todolist = TodolistItem.objects.all()    
    context = {
        'todolist': todolist
    }
    return render(request, 'todolist.html', context)


from main_app.form import TodolistItemForm
from django.shortcuts import redirect
def task_create(request):
    form = TodolistItemForm()
    if request.method == 'POST':
        form = TodolistItemForm(request.POST)
        if form.is_valid():
            form.save()
            
            return redirect('todolist') 
    else:
        form = TodolistItemForm()
    
    return render(request, 'task_create.html', {'form': form})

def task_update(request, update_id):
    task = TodolistItem.objects.get(id=update_id)
    if request.method == 'POST':
        form = TodolistItemForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('todolist')
    else:
        form =TodolistItemForm(instance=task)
    return render(request, 'task_update.html', {'form': form})
    








def task_delete(request, pk):
    task = TodolistItem.objects.get(id=pk)
    task.delete()
    return redirect('/')

    
        