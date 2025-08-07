from django.shortcuts import render,redirect
from learnapp.forms import userForm,userProfileForm,updateForm
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

# Create your views here.
def register(request):
    registered = False
    if request.method == 'POST':
        form1 = userForm(request.POST)
        form2 = userProfileForm(request.POST,request.FILES)
        if form1.is_valid() and form2.is_valid():
            # print("validation successful")
            # print(form1.cleaned_data['username'])
            # print(form1.cleaned_data['password'])
            # print(form2.cleaned_data['address'])
            user = form1.save()
            user.set_password(user.password)
            user.save()

            profile = form2.save(commit=False)
            profile.user = user
            registered = True

    else:
        form1=userForm()
        form2=userProfileForm()
    
    context = {
        'form1':form1,
        'form2':form2,
        'registered':registered
    }
    
    # return render(request,'registration.html',{"form1":form,'form2',form})
    return render(request,'registration.html',context)

def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username)
        print(password)

        user = authenticate(username=username,password=password)

        if user:
            if user.is_active:
                login(request,user)
                return redirect('home')
            else:
                return HttpResponse("<h1>User is not active</h1>")
        else:
            return HttpResponse("<h1>Please check your creds!...</h1>")
    return render(request, "login.html",{})

@login_required(login_url='login')
def home(request):
    return render (request, "home.html",{})

@login_required(login_url='login')
def user_logout(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def dashboard(request):
    return render(request, "dashboard.html",{})

@login_required(login_url='login')
def update(request):
    form = updateForm(instance=request.user)
    return render(request,"update.html",{'form':form})