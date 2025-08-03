from django.db import models
from django.contrib.auth.models import User

class Job(models.Model):
    employer = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    skills = models.CharField(max_length=200)
    deadline = models.DateField()

    def _str_(self):
        return self.title

class JobApplication(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applicant = models.ForeignKey(User, on_delete=models.CASCADE)
    resume = models.FileField(upload_to='resumes/')
    applied_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.applicant.username} applied to {self.job.title}"
from django.db import models
from django.contrib.auth.models import User

class JobApplication(models.Model):
    job = models.ForeignKey('Job', on_delete=models.CASCADE)
    applicant_name = models.CharField(max_length=100)
    email = models.EmailField()
    resume = models.FileField(upload_to='resumes/')
    applied_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.applicant_name} - {self.job.title}"