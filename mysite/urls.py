from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),

    # Аутентификация
    path('login/', auth_views.LoginView.as_view(
        template_name='blog/login.html',
        redirect_authenticated_user=True,  # если уже залогинен — сразу на главную
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]