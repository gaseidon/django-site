from django.urls import path, register_converter
from . import views
from . import converters

register_converter(converters.FourDigitConverter, "job4")


urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path("jobs/<job4:job_id>/", views.jobs, name='jobs'),
    path("message/<int:message_id>/", views.message, name='jobs')
]