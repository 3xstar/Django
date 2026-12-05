from django.contrib import admin
from django.urls import path
from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('club/', views.club_view, name='club'),
    path('logout/', views.logout_view, name='logout'),
]
