from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("match/<int:pk>/", views.match_detail, name="match_detail"),
    # path("thank-you/", views.thank_you, name="thank_you"),
    # path("login/", views.login_view, name="login"),
    # path("logout/", views.logout_view, name="logout"),
    # path("dashboard/", views.dashboard, name="dashboard"),
    # path("entry/<int:pk>/verify/", views.verify_entry, name="verify_entry"),
    # path("entry/<int:pk>/reject/", views.reject_entry, name="reject_entry"),
    path("terms/", views.terms_and_conditions, name="terms"),
]