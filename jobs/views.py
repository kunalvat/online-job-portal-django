from django.shortcuts import render,get_object_or_404
from .models import Job
from .forms import ApplicantForm

def job_list(request):
    jobs=Job.objects.all()
    return render(request,'jobs/job_list.html',{'jobs':jobs})

def apply_job(request,job_id):
    job=get_object_or_404(Job,id=job_id)
    if request.method=='POST':
        form=ApplicantForm(request.POST,request.FILES)
        if form.is_valid():
            applicant=form.save(commit=False)
            applicant.job=job
            applicant.save()
            return render(request,'jobs/thank_you.html')
        else:
            form=ApplicantForm()
        return render(request,'jobs/apply_job.html',{'form':form,'job':job}) 
            