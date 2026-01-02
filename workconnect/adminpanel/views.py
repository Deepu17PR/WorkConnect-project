
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Worker, Client, Job





# --------------------------------------------------
# ADMIN LOGIN
# --------------------------------------------------
def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("admin_dashboard")
        else:
            return render(request, "login.html", {"error": "Invalid username or password"})

    return render(request, "login.html")


# --------------------------------------------------
# ADMIN DASHBOARD
# --------------------------------------------------
@login_required
def admin_dashboard(request):
    workers = Worker.objects.all()
    clients = Client.objects.all()
    jobs = Job.objects.all()

    return render(request, "dashboard.html", {
        "workers": workers,
        "clients": clients,
        "jobs": jobs
    })


# --------------------------------------------------
# DELETE WORKER
# --------------------------------------------------
@login_required
def delete_worker(request, worker_id):
    Worker.objects.filter(id=worker_id).delete()
    return redirect("admin_dashboard")


# --------------------------------------------------
# DELETE CLIENT
# --------------------------------------------------
@login_required
def delete_client(request, client_id):
    Client.objects.filter(id=client_id).delete()
    return redirect("admin_dashboard")


# --------------------------------------------------
# LOGOUT
# --------------------------------------------------
def admin_logout(request):
    logout(request)
    return redirect("admin_login")


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------
def home(request):
    return render(request, "home.html")


# --------------------------------------------------
# WORKER REGISTRATION
# --------------------------------------------------
def worker_register(request):
    if request.method == "POST":
        worker = Worker.objects.create(
            name=request.POST.get("name"),
            skill=request.POST.get("skill"),
            phone=request.POST.get("phone")
        )

        messages.success(request, "Worker registered successfully!")
        return redirect("worker_welcome", worker_id=worker.id)

    return render(request, "worker_register.html")


# --------------------------------------------------
# WORKER WELCOME PAGE
# --------------------------------------------------
def worker_welcome(request, worker_id):
    worker = Worker.objects.get(id=worker_id)
    return render(request, "worker_welcome.html", {"worker": worker})


# --------------------------------------------------
# WORKER PROFILE EDIT
# --------------------------------------------------
def worker_profile_edit(request, worker_id):
    worker = Worker.objects.get(id=worker_id)

    if request.method == "POST":
        worker.name = request.POST.get("name")
        worker.skill = request.POST.get("skill")
        worker.phone = request.POST.get("phone")
        worker.save()

        messages.success(request, "Profile updated successfully!")
        return redirect("worker_welcome", worker_id=worker.id)

    return render(request, "worker_profile_edit.html", {"worker": worker})


# --------------------------------------------------
# CLIENT REGISTRATION
# --------------------------------------------------
def client_register(request):
    if request.method == "POST":
        client = Client.objects.create(
            name=request.POST.get("name"),
            phone=request.POST.get("phone")
        )

        messages.success(request, "Client registered successfully!")
        return redirect("post_job", client_id=client.id)

    return render(request, "client_register.html")


# --------------------------------------------------
# CLIENT POST JOB
# --------------------------------------------------
def post_job(request, client_id):
    client = get_object_or_404(Client, id=client_id)

    if request.method == "POST":
        Job.objects.create(
            client=client,
            title=request.POST.get("title"),
            description=request.POST.get("description"),
            price=request.POST.get("price"),
            skill_required=request.POST.get("skill_required"),
        )

        messages.success(request, "Job posted successfully!")
        return redirect("job_success", client_id=client.id)

    return render(request, "post_job.html", {"client": client})


# --------------------------------------------------
# JOB SUCCESS + CLIENT JOB LIST
# --------------------------------------------------
def job_success(request, client_id):
    client = get_object_or_404(Client, id=client_id)
    jobs = Job.objects.filter(client=client)

    return render(request, "job_success.html", {
        "client": client,
        "jobs": jobs
    })


# --------------------------------------------------
# EDIT JOB
# --------------------------------------------------
def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    client = job.client

    if request.method == "POST":
        job.title = request.POST.get("title")
        job.description = request.POST.get("description")
        job.price = request.POST.get("price")
        job.skill_required = request.POST.get("skill_required")
        job.save()

        messages.success(request, "Job updated successfully!")
        return redirect("job_success", client_id=client.id)

    return render(request, "edit_job.html", {"job": job})


# --------------------------------------------------
# DELETE JOB
# --------------------------------------------------
def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    client_id = job.client.id
    job.delete()

    messages.success(request, "Job deleted successfully!")
    return redirect("job_success", client_id=client_id)


# --------------------------------------------------
# WORKER — RELATED JOBS
# --------------------------------------------------
def related_jobs(request, worker_id):
    worker = Worker.objects.get(id=worker_id)
    jobs = Job.objects.filter(skill_required__iexact=worker.skill)

    if not jobs:
        messages.info(request, "No jobs available for your skill right now.")

    return render(request, "related_jobs.html", {
        "worker": worker,
        "jobs": jobs
    })


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')




# # views.py
# from django.shortcuts import redirect, get_object_or_404
# from .models import Job, Worker, Application
# from django.http import HttpResponse

# def apply_job(request, job_id, worker_id):
#     job = get_object_or_404(Job, id=job_id)
#     worker = get_object_or_404(Worker, id=worker_id)

#     # Prevent duplicate applications
#     application, created = Application.objects.get_or_create(
#         job=job,
#         worker=worker
#     )

#     whatsapp_url = (
#         f"https://wa.me/{job.client.phone}"
#         f"?text=Hello%20{job.client.name},%20"
#         f"I%20am%20{worker.name}.%20"
#         f"I%20am%20interested%20in%20the%20job:%20{job.title}"
#     )

#     return redirect(whatsapp_url)

