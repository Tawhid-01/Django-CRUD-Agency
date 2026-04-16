from django.urls import path
from .views import *
urlpatterns = [
    path('', loginPage, name='login'),
    path('register/', registerPage, name='register'),
    path('logout/', logoutPage, name='logout'),
    path('dashboard/', dashboardPage, name='dashboard'),
    path('agency/', agencyPage, name='agency'),
    path('agency-edit/<int:id>/', agencyEditPage, name='agencyEdit'),
    path('agency-delete/<int:id>/', agencyDeletePage, name='agencyDelete'),
    path('service/', servicePage, name='service'),
    path('service-edit/<int:id>/', serviceEditPage, name='serviceEdit'),
    path('service-delete/<int:id>/', serviceDeletePage, name='serviceDelete'),
]
