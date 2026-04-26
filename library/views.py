from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required

# 1. 注册 (使用 UserCreationForm)
def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # 注册完直接登录
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'library/register.html', {'form': form})

# 2. 登录 (老师要求：使用 authenticate 和 login 函数)
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            # 关键：手动验证账密
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user) # 验证通过，开启 Session
                return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'library/login.html', {'form': form})

# 3. 登出
def logout_view(request):
    logout(request)
    return redirect('index')

# 4. 模拟首页 (为了测试)
def index(request):
    return render(request, 'library/index.html')