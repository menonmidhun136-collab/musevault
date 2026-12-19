from django.urls import path
from museapp.views import home_view,login_view,signup_view,user_module

urlpatterns = [
    path('login/',login_view, name='login'),
    path('', home_view, name='home'),
    path('signup/', signup_view, name='signup'),
    path('user-module/',user_module, name='user_module'),
]
