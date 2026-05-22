from django.shortcuts import render,redirect
from django.views import View
from todouser.forms import *
# Create your views here.

class DashboardView(View):
    def get(self,request):
        todolist=Todo.objects.filter(user=request.user)
        return render(request,"dashoard.html",{"todos":todolist})
    
class AddTodoView(View):
    def get(self,request):
        form=TodoForm()
        return render(request,"addTodo.html",{"form":form})
    def post(self,request):
        form_data=TodoForm(data=request.POST)
        user=request.user
        if form_data.is_valid():
            todo=form_data.save(commit=False)
            todo.user=user
            todo.save()
            return redirect('dashb')
        return render(request,"addTodo.html",{"form":form_data})

class DeleteTodoView(View):
    def get(self,request,**kwargs):
        tid= kwargs.get('id')
        Todo.objects.get(id=tid).delete()
        return redirect('dashb')
    
class EditTodoView(View):
    def get(self,request,**kwargs):
        tid=kwargs.get('id')
        todo=Todo.objects.get(id=tid)
        form=TodoForm(instance=todo)
        return render(request,"editTodo.html",{"form":form})
    def post(self,request,**kwargs):
        tid=kwargs.get('id')
        todo=Todo.objects.get(id=tid)
        form_data=TodoForm(instance=todo,data=request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('dashb')
        return render(request,"editTodo.html",{"form":form_data})






