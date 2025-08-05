from django.contrib import admin
from .models import Company, JobPost, Applicant, Application

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'employee_count', 'created_at']
    list_filter = ['location', 'created_at']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(JobPost)
class JobPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'job_type', 'experience_level', 'location', 'is_active', 'posted_date']
    list_filter = ['job_type', 'experience_level', 'is_active', 'posted_date', 'company']
    search_fields = ['title', 'description', 'company__name']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['is_active']

@admin.register(Applicant)
class ApplicantAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'experience_years', 'created_at']
    list_filter = ['experience_years', 'created_at']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'user__email']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['applicant', 'job_post', 'status', 'applied_date']
    list_filter = ['status', 'applied_date', 'job_post__company']
    search_fields = ['applicant__user__username', 'job_post__title', 'job_post__company__name']
    readonly_fields = ['applied_date']
    list_editable = ['status']
