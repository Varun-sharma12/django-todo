from django.shortcuts import render, redirect
from .models import Task
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .forms import CustomCreationForm
from django.contrib.auth.views import LoginView


class CustomLoginView(LoginView):
   template_name = 'registration/login.html'
   redirect_authenticated_user=True
   

# Create your views here.
@login_required
def index(request):

  if request.method == "POST":
    title = request.POST.get("title")
    if title:
      Task.objects.create(
         user=request.user,
         title=title)
    return redirect('/')
  tasks = Task.objects.filter(user=request.user)
  
  return render(request, 'index.html', {"tasks":tasks})

def signup(request):
   if request.method=="POST":
      form = CustomCreationForm(request.POST)
      if form.is_valid():
         user = form.save()         # create user
         login(request, user) 
         return redirect('/')
      
   else:
      form = CustomCreationForm()

   return render(request,'registration/signup.html',{'form':form})

def delete_task(request, id):
  task = Task.objects.get(id=id)
  task.delete()
  return redirect("/")

def toggle_task(request, id):
  task = Task.objects.get(id=id)
  task.completed = not task.completed
  task.save()
  return redirect("/")

def edit_task(request, id):
  task = Task.objects.get(id=id)

  if request.method == "POST":
    new_title = request.POST.get("title")
    if new_title:
            task.title = new_title
            task.save()
    return redirect("/")

  return render(request, "edit.html", {"task": task})