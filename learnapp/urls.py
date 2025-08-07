from django.urls import path
from learnapp import views

urlpatterns = [
    path('',views.register,name="register"),
    path('login',views.user_login,name="login"),
    path('logout',views.user_logout,name="logout"),
    path('home',views.home,name="home"),
    path('dashboard',views.dashboard,name="dashboard"),
    path('update',views.update,name="update")
]