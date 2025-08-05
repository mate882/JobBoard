from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Job URLs
    path('', views.job_list, name='job_list'),
    path('jobs/<int:pk>/', views.job_detail, name='job_detail'),
    path('jobs/create/', views.job_create, name='job_create'),
    path('jobs/<int:pk>/apply/', views.apply_job, name='apply_job'),
    
    # Company URLs
    path('companies/', views.company_list, name='company_list'),
    path('companies/<int:pk>/', views.company_detail, name='company_detail'),
    path('companies/create/', views.company_create, name='company_create'),
    
    # Applicant URLs
    path('register/', views.applicant_register, name='register'),
    path('profile/', views.applicant_profile, name='applicant_profile'),
    path('my-applications/', views.application_list, name='application_list'),
    
    # Authentication URLs
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # API URLs
    path('api/jobs/search/', views.api_job_search, name='api_job_search'),
]
