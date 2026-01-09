from django.urls import path
from .views import login_view, cadastro, dashboard, logout_view

urlpatterns = [
    path('', login_view, name='login'),
    path('cadastro/', cadastro, name='cadastro'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', logout_view, name='logout'),
]
