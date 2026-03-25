from django.urls import path
from . import views

urlpatterns = [
    path('', views.contact_list, name='contact_list'),
    path('add/', views.add_contact, name='add_contact'),
    path('view/<str:name>/', views.view_contact, name='view_contact'),
    path('edit/<str:name>/', views.edit_contact, name='edit_contact'),
    path('delete/<str:name>/', views.delete_contact, name='delete_contact'),

    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]