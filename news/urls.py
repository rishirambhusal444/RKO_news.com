# news/urls.py
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

app_name = 'news'  # Important for namespacing

urlpatterns = [
    path('news_post/', views.news_post, name='news_post'),   # create news
    path('', views.news_home, name='news_home'),   # display news
    path('news_home', views.news_home, name='news_home'),   # display news
    path('news_delete/<int:news_id>/', views.news_delete, name='news_delete'),  # delete news
    path('news/update/<int:pk>/', views.news_post, name='news_update'),  # update news
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
