from django.urls import path
from .views import RegisterView, home, LoginView

urlpatterns = [
    path('', home, name='home'),
    path('regis', RegisterView.as_view(), name='regis'),
    path('login', LoginView.as_view(), name='login')
]