from django.urls import path
from .views import PostListView, PostCreateView, SignUpView  # Добавили SignUpView

urlpatterns = [
    path('', PostListView.as_view(), name='home'),
    path('post/new/', PostCreateView.as_view(), name='post_create'),
    path('signup/', SignUpView.as_view(), name='signup'),  # <--- Новый маршрут
]