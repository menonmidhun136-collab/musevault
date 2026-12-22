from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('user-module/', views.user_module, name='user_module'),
    path('admin_page/', views.admin_view, name='admin_page'),
    path('artifact/', views.artifact_view, name='artifact'),
    path('exhibition/', views.exhibition_view, name='exhibition'),
    path('exhibition-party/', views.exhibition_party_view, name='exhibition_party'),
    path('view-users/', views.view_user, name='view_user'),
    path('exibition_homepage/', views.exibition_homepage,name='exibition_homepage'),
    path('workshop-management/', views.workshop_management, name='workshop_management'),
    path('report/', views.report_view, name='report'),
    path('workshops/', views.workshop_homepage, name='workshop_homepage'),
]