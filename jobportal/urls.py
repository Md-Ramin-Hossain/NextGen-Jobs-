
from django.urls import path
from jobportal.views import *

urlpatterns = [

    # ==============================
    # HOMEPAGE
    # ==============================
    path(
        '',
        home_view,
        name='home_view'
    ),

    # ==============================
    # AUTHENTICATION
    # ==============================
    path(
        'register/',
        register_view,
        name='register_view'
    ),

    path(
        'login/',
        login_view,
        name='login_view'
    ),

    path(
        'logout/',
        logout_view,
        name='logout_view'
    ),

    # ==============================
    # ADMIN DASHBOARD
    # ==============================
    path(
        'admin-dashboard/',
        admin_dashboard_view,
        name='admin_dashboard_view'
    ),

    # ==============================
    # USER DASHBOARD
    # ==============================
    path(
        'dashboard/',
        dashboard_view,
        name='dashboard_view'
    ),

    # ==============================
    # PROFILE
    # ==============================
    path(
        'profile-view/',
        profile_view,
        name='profile_view'
    ),

    path(
        'update-profile-view/',
        update_profile_view,
        name='update_profile_view'
    ),

    # ==============================
    # JOB MANAGEMENT
    # ==============================
    path(
        'browse-job/',
        browse_job_view,
        name='browse_job_view'
    ),

    path(
        'job-details/<str:id>/',
        job_details_view,
        name='job_details_view'
    ),

    path(
        'post-job/',
        post_job_view,
        name='post_job_view'
    ),

    path(
        'update-job/<str:id>/',
        update_job_view,
        name='update_job_view'
    ),

    path(
        'delete-job/<str:id>/',
        delete_job_view,
        name='delete_job_view'
    ),

    # ==============================
    # JOB APPLICATIONS
    # ==============================
    path(
        'apply-job/<str:id>/',
        apply_job_view,
        name='apply_job_view'
    ),

    path(
        'my-applications/',
        my_application,
        name='my_application_view'
    ),

    # ==============================
    # CANDIDATE MANAGEMENT
    # ==============================
    path(
        'candidate-list/',
        candidate_list_view,
        name='candidate_list_view'
    ),

    # ==============================
    # APPLICATION STATUS MANAGEMENT
    # ==============================
    path(
        'update-application-status/<str:id>/',
        update_application_status_view,
        name='update_application_status_view'
    ),

    # ==============================
    # SOCIAL AUTHENTICATION
    # ==============================
    path(
        'social-complete/',
        social_complete_view,
        name='social_complete_view'
    ),

]
