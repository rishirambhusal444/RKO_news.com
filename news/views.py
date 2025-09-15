from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils import timezone
from .models import News, NewsImage

# --------------------------
# Role Checks
# --------------------------
def superuser_required(view_func):
    return user_passes_test(lambda u: u.is_superuser)(view_func)

def staff_required(view_func):
    return user_passes_test(lambda u: u.is_staff)(view_func)

# --------------------------
# Login view
# --------------------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            
            if user.is_superuser:
                return redirect('admin_dashboard')
            elif user.is_staff:
                return redirect('news_post')
            else:
                messages.error(request, "You do not have access to staff or admin panel")
                logout(request)
                return redirect('login')
        else:
            messages.error(request, "Invalid username or password")
    
    return render(request, 'login.html')

# --------------------------
# Logout
# --------------------------
def logout_view(request):
    logout(request)
    return redirect('login')

# --------------------------
# Register (optional for normal users)
# --------------------------
def register_view(request):
    context = {}
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Passwords do not match")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect('/')
        context['username'] = username
        context['email'] = email
    return render(request, 'register.html', context)

# --------------------------
# News Post (only for staff)
# --------------------------
@login_required
@staff_required
def news_post(request, pk=None):
    news_to_update = None
    if pk:
        news_to_update = get_object_or_404(News, pk=pk)

    if request.method == "POST":
        location = request.POST.get('location')
        headline = request.POST.get('headline')
        subheadline = request.POST.get('subheadline')
        images = request.FILES.getlist('image')

        if news_to_update:
            news_to_update.location = location
            news_to_update.headline = headline
            news_to_update.subheadline = subheadline
            if images:
                for img in images:
                    NewsImage.objects.create(news=news_to_update, image=img)
            news_to_update.save()
            messages.success(request, "News updated successfully!")
        else:
            news_item = News.objects.create(
                location=location,
                headline=headline,
                subheadline=subheadline,
                created_at=timezone.now(),
                author=request.user
            )
            for img in images:
                NewsImage.objects.create(news=news_item, image=img)
            messages.success(request, "News posted successfully!")
        return redirect('news_post')

    news_list = News.objects.prefetch_related('images').order_by('-created_at')[:20]
    for news in news_list:
        news.main_image = news.images.first()
    return render(request, 'news_post.html', {'news_list': news_list , 'news_to_update': news_to_update})

# --------------------------
# News Home (everyone can see)
# --------------------------
def news_home(request):
    news_list = News.objects.prefetch_related('images').order_by('-created_at')[:20]
    for news in news_list:
        news.main_image = news.images.first()
    return render(request, 'news.html', {'news_list': news_list})

# --------------------------
# Delete News (author or staff)
# --------------------------
@login_required
@staff_required
def news_delete(request, news_id):
    news = get_object_or_404(News, pk=news_id)
    if request.user == news.author or request.user.is_superuser:
        news.delete()
        messages.success(request, "News deleted successfully!")
    else:
        messages.error(request, "You cannot delete this news!")
    return redirect('news_post')

# --------------------------
# Admin Dashboard (superuser)
# --------------------------
@superuser_required
def admin_dashboard(request):
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'admin_dashboard.html', {'users': users})

@superuser_required
def create_staff(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        is_staff = request.POST.get('is_staff') == 'on'
        is_superuser = request.POST.get('is_superuser') == 'on'

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('create_staff')

        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            is_staff=is_staff,
            is_superuser=is_superuser
        )
        messages.success(request, "Staff created successfully!")
        return redirect('admin_dashboard')

    return render(request, 'create_staff.html')

@superuser_required
def delete_user(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    if user.is_superuser:
        messages.error(request, "Cannot delete superuser!")
    else:
        user.delete()
        messages.success(request, "User deleted successfully!")
    return redirect('admin_dashboard')
