from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Company, JobPost, Applicant, Application

class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['name', 'description', 'website', 'logo', 'location', 'established_date', 'employee_count']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'established_date': forms.DateInput(attrs={'type': 'date'}),
        }

class JobPostForm(forms.ModelForm):
    class Meta:
        model = JobPost
        fields = [
            'company', 'title', 'description', 'requirements', 'job_type', 
            'experience_level', 'salary_min', 'salary_max', 'location', 
            'application_deadline', 'skills_required'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'requirements': forms.Textarea(attrs={'rows': 4}),
            'application_deadline': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'skills_required': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Python, Django, JavaScript, etc.'}),
        }

class JobFilterForm(forms.Form):
    JOB_TYPES = [('', 'All Types')] + JobPost.JOB_TYPES
    EXPERIENCE_LEVELS = [('', 'All Levels')] + JobPost.EXPERIENCE_LEVELS
    
    search = forms.CharField(max_length=200, required=False, widget=forms.TextInput(attrs={'placeholder': 'Search jobs...'}))
    job_type = forms.ChoiceField(choices=JOB_TYPES, required=False)
    experience_level = forms.ChoiceField(choices=EXPERIENCE_LEVELS, required=False)
    location = forms.CharField(max_length=200, required=False, widget=forms.TextInput(attrs={'placeholder': 'Location...'}))
    salary_min = forms.DecimalField(max_digits=10, decimal_places=2, required=False, widget=forms.NumberInput(attrs={'placeholder': 'Min Salary'}))

class ApplicantRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

class ApplicantProfileForm(forms.ModelForm):
    class Meta:
        model = Applicant
        fields = [
            'phone', 'address', 'date_of_birth', 'linkedin_profile', 
            'portfolio_website', 'skills', 'experience_years', 'education', 'resume'
        ]
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'skills': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Python, Django, JavaScript, etc.'}),
            'education': forms.Textarea(attrs={'rows': 4}),
        }

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['cover_letter']
        widgets = {
            'cover_letter': forms.Textarea(attrs={'rows': 6, 'placeholder': 'Tell us why you are interested in this position...'})
        }
