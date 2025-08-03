from django.shortcuts import render, redirect
from .models import Job
from django.contrib.auth.decorators import login_required
from django import forms

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'location', 'skills', 'deadline']

@login_required
def post_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user
            job.save()
            return redirect('job_list')  # will create this later
    else:
        form = JobForm()
    return render(request, 'jobs/post_job.html', {'form': form})
from django.shortcuts import render
from .models import Job

def job_list(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

from .models import JobApplication
from django import forms

class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['applicant_name', 'email', 'resume']

def apply_for_job(request, job_id):
    job = Job.objects.get(id=job_id)
    if request.method == 'POST':
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.save()
            return redirect('job_list')
    else:
        form = JobApplicationForm()
    return render(request, 'jobs/apply.html', {'form': form, 'job': job})

from .models import JobApplication
from django import forms

class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['applicant_name', 'email', 'resume']

def apply_for_job(request, job_id):
    job = Job.objects.get(id=job_id)
    if request.method == 'POST':
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.save()
            return redirect('job_list')
    else:
        form = JobApplicationForm()
    return render(request, 'jobs/apply.html', {'form': form, 'job': job})