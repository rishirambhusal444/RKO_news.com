from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from news import views  # your app views
app_name = 'news'  # ← important for namespacing

urlpatterns = [
    path('admin/', admin.site.urls),

    # News app URLs
    path('', include('news.urls')),

    # Django's built-in auth URLs (login, logout, password reset, etc.)
    path('accounts/', include('django.contrib.auth.urls')),

path('news/', views.news_home, name='news_home'),
path('news/post/', views.news_post, name='news_post'),
path('news/delete/<int:news_id>/', views.news_delete, name='news_delete'),
path('login/', views.login_view, name='login'),
path('logout/', views.logout_view, name='logout'),
path('register/', views.register_view, name='register'),


    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('create_staff/', views.create_staff, name='create_staff'),
    path('delete_user/<int:user_id>/', views.delete_user, name='delete_user'),
]

# Serve media & static during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
