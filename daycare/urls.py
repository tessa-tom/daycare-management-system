from django.urls import path
from . import views
urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("children/", views.child_list, name="child_list"),
    path("children/add/", views.child_create, name="child_create"),
    path("children/<int:pk>/status/", views.child_status, name="child_status"),
    path("book/", views.booking_create, name="booking_create"),
    path("attendance/", views.attendance_list, name="attendance_list"),
    path("attendance/add/", views.attendance_create, name="attendance_create"),
    path("booking/<int:pk>/<str:status>/", views.booking_update, name="booking_update"),
]
