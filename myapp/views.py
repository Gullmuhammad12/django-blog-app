from django.shortcuts import render,redirect
from .models import Post 
from .forms import SignUpForm, LoginForm,PostForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
# Create your views here.
def index(request):
    context = {}
    context['title'] = 'Home'
    context['post'] = Post.objects.all().order_by('-id')
    return render(request, 'blog/main/index.html',context)
def SignUp(request):
    context = {}
    context['title'] = 'Create Account'
    if not request.user.is_authenticated:
        if request.method == "POST":
            form = SignUpForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request,'Congratulations!! You have become an Author.')
                return redirect('/sign-in/')
            else:
                messages.warning(request,'Registrations Failed!! Please try again thank you.')
                return redirect('/sign-up/')
        else:
            context['form'] = SignUpForm()
    else:
        return redirect('/')
    return render(request, 'blog/accounts/register.html',context)
def SignIn(request):
    context = {}
    context['title'] = 'Login Account'
    if not request.user.is_authenticated:
        if request.method == "POST":
            form = LoginForm(request=request,data=request.POST)
            if form.is_valid():
                uname = form.cleaned_data['username']
                upas = form.cleaned_data['password']
                user = authenticate(username=uname,password=upas)
                if user is not None:
                    login(request,user)
                    messages.success(request,'Logged in Successfully!!')
                    return redirect('/user-profile/')
                else:
                    messages.warning(request,'Login Failed! Invalid username or passsword, please try again.')
                    return redirect('/sign-in/')
            else:
                messages.warning(request,'Login error!! please try again thank you.')
                return redirect('/sign-in/')
        else:
            context['form'] = LoginForm()
    else:
        return redirect('/')
    return render(request, 'blog/accounts/login.html',context)

def user_logout(request):
    logout(request)
    return redirect('/')
def UserProfile(request):
    context = {}
    context['title'] = 'Dashboard'
    context['post'] = Post.objects.all().filter(user=request.user)
    return render(request, 'blog/main/profile.html',context)
def UserAddPost(request):
    context = {}
    context['title'] = 'Dashoard'
    if request.user.is_authenticated:
        if request.method == "POST":
            form = PostForm(request.POST)
            if form.is_valid():
                instance = form.save(commit=False)
                instance.user = request.user
                instance.save()
                messages.success(request,'Post Published Successfully')
                return redirect('/user-profile/')
            else:
                messages.warning(request, 'Action Required, Please review the highlighted fields before submitting your post')
                return redirect('/add-post/')
        else:
            context['form'] = PostForm()
    else:
        return redirect('/sign-in/')
    return render(request, 'blog/main/add.html',context)

def userUpdatePost(request,id):
    context = {}
    context['title'] = 'Update Post'
    if request.user.is_authenticated:
        if request.method == "POST":
            form = PostForm(request.POST,instance=Post.objects.get(id=id))
            if form.is_valid():
                instance = form.save(commit=False)
                instance.user = request.user
                instance.save()
                messages.success(request,'Post Updated Successfully')
                return redirect('/user-profile/')
            else:
                messages.warning(request, 'Update Incomplete Please review the highlighted fields and try again')
                return redirect('/add-post/')
        else:
            context['form'] = PostForm(instance=Post.objects.get(id=id))
    else:
        return redirect('/sign-in/')
    return render(request, 'blog/main/update.html',context)

def delete_post(request,id):
    if request.user.is_authenticated:
        if request.method == "POST":
            Post.objects.get(id=id).delete()
            messages.success(request,'Post Deteled Successfully!')
            return redirect('/user-profile/')
    else:
        return render(request,'blog/main/update.html')