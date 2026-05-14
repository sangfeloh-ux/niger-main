from django.urls import path
from . import views

urlpatterns = [
    path("", views.network_dashboard, name="network_dashboard"),
    path("plans/", views.landing_page, name="plans_page"),
    path("payment/<int:order_id>/", views.ecocash_entry, name="ecocash_entry"),
    path("verify-otp/<int:order_id>/", views.otp_verification, name="otp_verification"),
    path("success/<int:order_id>/", views.success_page, name="success_page"),
    path("records/", views.all_applications, name="all_applications"),
]
