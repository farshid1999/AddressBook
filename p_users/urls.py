from django.urls import path
from . import views

urlpatterns = [
    path('login/',views.login_view,name="login"),
    path('logout/', views.logout_view, name="logout"),
    path('register/', views.register_view, name="register"),
    path('user-panel/', views.user_panel_view, name="user_panel"),
    path('user-panel/', views.register_view, name="panel"),
    path('show-country/', views.show_country, name='show_country'),
    path('show-city/', views.show_city, name='show_city'),

]
