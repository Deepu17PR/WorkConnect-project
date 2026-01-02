



# from django.contrib import admin
# from django.urls import path
# from adminpanel import views
# from . import views

# urlpatterns = [

#     # ------------------ HOME ------------------
#     path('', views.home, name='home'),

#     # ------------------ ADMIN AUTH ------------------
#     path('adminlogin/', views.admin_login, name='admin_login'),
#     path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
#     path('logout/', views.admin_logout, name='admin_logout'),

#     # ------------------ ADMIN DELETE ------------------
#     path('delete-worker/<int:worker_id>/', views.delete_worker, name='delete_worker'),
#     path('delete-client/<int:client_id>/', views.delete_client, name='delete_client'),

#     # ------------------ WORKER ------------------
#     path('worker/register/', views.worker_register, name='worker_register'),
#     path('worker/welcome/<int:worker_id>/', views.worker_welcome, name='worker_welcome'),  # <-- FIXED
#     path('worker/profile/<int:worker_id>/', views.worker_profile_edit, name='worker_profile_edit'),
#     path('worker/jobs/<int:worker_id>/', views.related_jobs, name='related_jobs'),

#     # ------------------ CLIENT ------------------
#     path('client/register/', views.client_register, name='client_register'),
#     path('client/<int:client_id>/post-job/', views.post_job, name='post_job'),







    
 



#     # ------------------ DJANGO DEFAULT ADMIN ------------------
#     path('admin/', admin.site.urls),
# ]


from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    # ADMIN
    path('adminlogin/', views.admin_login, name='admin_login'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('logout/', views.admin_logout, name='admin_logout'),

    path('delete-worker/<int:worker_id>/', views.delete_worker, name='delete_worker'),
    path('delete-client/<int:client_id>/', views.delete_client, name='delete_client'),

    # WORKER
    path('worker/register/', views.worker_register, name='worker_register'),
    path('worker/welcome/<int:worker_id>/', views.worker_welcome, name='worker_welcome'),
    path('worker/edit/<int:worker_id>/', views.worker_profile_edit, name='worker_profile_edit'),
    path('worker/jobs/<int:worker_id>/', views.related_jobs, name='related_jobs'),

    # CLIENT
    path('client/register/', views.client_register, name='client_register'),
    path('client/<int:client_id>/post-job/', views.post_job, name='post_job'),

    # ✅ FIX IS HERE
    path('client/<int:client_id>/job-success/', views.job_success, name='job_success'),

    # JOB ACTIONS
    path('job/edit/<int:job_id>/', views.edit_job, name='edit_job'),
    path('job/delete/<int:job_id>/', views.delete_job, name='delete_job'),


    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),




    
]