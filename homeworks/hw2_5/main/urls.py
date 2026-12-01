from django.urls import path

from . import views

app_name = 'main'

urlpatterns = [
    path('', views.book_list, name='index'),
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('books/', views.book_list, name='index'),
    path('books/create/', views.book_create, name='book_create'),
    path("logout/", views.logout, name="logout"),
    path("profile/", views.profile, name="profile"),
]
