from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Company, JobPost, Applicant, Application
from .forms import (
    CompanyForm, JobPostForm, JobFilterForm, ApplicantRegistrationForm,
    ApplicantProfileForm, ApplicationForm
)

def job_list(request):
    jobs = JobPost.objects.filter(is_active=True).select_related('company')
    form = JobFilterForm(request.GET)
    
    if form.is_valid():
        search = form.cleaned_data.get('search')
        job_type = form.cleaned_data.get('job_type')
        experience_level = form.cleaned_data.get('experience_level')
        location = form.cleaned_data.get('location')
        salary_min = form.cleaned_data.get('salary_min')
        
        if search:
            jobs = jobs.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(company__name__icontains=search)
            )
        
        if job_type:
            jobs = jobs.filter(job_type=job_type)
        
        if experience_level:
            jobs = jobs.filter(experience_level=experience_level)
        
        if location:
            jobs = jobs.filter(location__icontains=location)
        
        if salary_min:
            jobs = jobs.filter(salary_min__gte=salary_min)
    
    paginator = Paginator(jobs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'form': form,
        'total_jobs': jobs.count()
    }
    return render(request, 'jobs/job_list.html', context)

def job_detail(request, pk):
    job = get_object_or_404(JobPost, pk=pk, is_active=True)
    user_applied = False
    
    if request.user.is_authenticated:
        try:
            applicant = request.user.applicant
            user_applied = Application.objects.filter(job_post=job, applicant=applicant).exists()
        except Applicant.DoesNotExist:
            pass
    
    context = {
        'job': job,
        'user_applied': user_applied,
        'skills': job.get_skills_list()
    }
    return render(request, 'jobs/job_detail.html', context)

def company_list(request):
    companies = Company.objects.annotate(job_count=Count('job_posts')).order_by('-job_count')
    
    paginator = Paginator(companies, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'companies/company_list.html', {'page_obj': page_obj})

def company_detail(request, pk):
    company = get_object_or_404(Company, pk=pk)
    jobs = JobPost.objects.filter(company=company, is_active=True)
    
    context = {
        'company': company,
        'jobs': jobs,
        'job_count': jobs.count()
    }
    return render(request, 'companies/company_detail.html', context)

@login_required
def company_create(request):
    if request.method == 'POST':
        form = CompanyForm(request.POST, request.FILES)
        if form.is_valid():
            company = form.save()
            messages.success(request, 'Company created successfully!')
            return redirect('company_detail', pk=company.pk)
    else:
        form = CompanyForm()
    
    return render(request, 'companies/company_form.html', {'form': form, 'title': 'Create Company'})

@login_required
def job_create(request):
    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            job = form.save()
            messages.success(request, 'Job posted successfully!')
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobPostForm()
    
    return render(request, 'jobs/job_form.html', {'form': form, 'title': 'Post a Job'})

def applicant_register(request):
    if request.method == 'POST':
        form = ApplicantRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Applicant.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Registration successful! Please complete your profile.')
            return redirect('applicant_profile')
    else:
        form = ApplicantRegistrationForm()
    
    return render(request, 'registration/register.html', {'form': form})

@login_required
def applicant_profile(request):
    try:
        applicant = request.user.applicant
    except Applicant.DoesNotExist:
        applicant = Applicant.objects.create(user=request.user)
    
    if request.method == 'POST':
        form = ApplicantProfileForm(request.POST, request.FILES, instance=applicant)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('applicant_profile')
    else:
        form = ApplicantProfileForm(instance=applicant)
    
    applications = Application.objects.filter(applicant=applicant).select_related('job_post__company')
    
    context = {
        'form': form,
        'applicant': applicant,
        'applications': applications,
        'skills': applicant.get_skills_list()
    }
    return render(request, 'applicants/profile.html', context)

@login_required
def apply_job(request, pk):
    job = get_object_or_404(JobPost, pk=pk, is_active=True)
    
    try:
        applicant = request.user.applicant
    except Applicant.DoesNotExist:
        messages.error(request, 'Please complete your profile before applying.')
        return redirect('applicant_profile')
    
    if Application.objects.filter(job_post=job, applicant=applicant).exists():
        messages.warning(request, 'You have already applied for this job.')
        return redirect('job_detail', pk=pk)
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.job_post = job
            application.applicant = applicant
            application.save()
            messages.success(request, 'Application submitted successfully!')
            return redirect('job_detail', pk=pk)
    else:
        form = ApplicationForm()
    
    context = {
        'form': form,
        'job': job
    }
    return render(request, 'applications/apply.html', context)

@login_required
def application_list(request):
    applications = Application.objects.filter(applicant__user=request.user).select_related('job_post__company')
    
    status_filter = request.GET.get('status')
    if status_filter:
        applications = applications.filter(status=status_filter)
    
    paginator = Paginator(applications, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'status_choices': Application.STATUS_CHOICES,
        'current_status': status_filter
    }
    return render(request, 'applications/application_list.html', context)

def api_job_search(request):
    query = request.GET.get('q', '')
    if len(query) < 2:
        return JsonResponse({'jobs': []})
    
    jobs = JobPost.objects.filter(
        Q(title__icontains=query) | Q(company__name__icontains=query),
        is_active=True
    ).select_related('company')[:10]
    
    results = []
    for job in jobs:
        results.append({
            'id': job.id,
            'title': job.title,
            'company': job.company.name,
            'location': job.location,
            'job_type': job.get_job_type_display()
        })
    
    return JsonResponse({'jobs': results})


def user_logout(request):
    logout(request)
    return redirect('login')
