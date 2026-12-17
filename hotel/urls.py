from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("bron/", views.booking_create, name="booking_create"),
    path("mening-bronlarim/", views.my_bookings, name="my_bookings"),
    path("bron/<int:pk>/bekor-qilish/", views.cancel_booking, name="cancel_booking"),
    path("royxatdan-otish/", views.register, name="register"),
    path("kirish/", auth_views.LoginView.as_view(template_name="hotel/login.html"), name="login"),
    path("chiqish/", auth_views.LogoutView.as_view(), name="logout"),
]
