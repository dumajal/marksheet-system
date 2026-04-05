from django.urls import path
from . import views
urlpatterns = [
path('',views.home,name='home'),
path('register/',views.register,name='register'),
path('login/',views.user_login,name='login'),
path('logout/',views.user_logout,name='logout'),
path('dashboard/',views.admin_dashboard,name='admin_dashboard'),
path('add_marks/<int:id>/',views.add_marks,name='add_marks'),
path('delete/<int:id>/',views.delete_user,name='delete'),
path('marksheet/',views.marksheet,name='marksheet'),
]