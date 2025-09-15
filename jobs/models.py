from django.db import models

class Job(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField()
    location=models.CharField(max_length=100)
    posted_on=models.DateTimeField(auto_now_add=True)
    
class Applicant(models.Model):
        name=models.CharField(max_length=100)
        email=models.EmailField()
        resume=models.FileField(upload_to='resumes/')
        applied_on=models.DateTimeField(auto_now_add=True)
        job=models.ForeignKey(Job, on_delete=models.CASCADE)
        