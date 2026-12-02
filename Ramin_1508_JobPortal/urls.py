
from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve
from django.urls import path, include, re_path

from jobportal.views import *


urlpatterns = [

    # ==========================================
    # DJANGO ADMIN
    # ==========================================

    path(
        'admin/',
        admin.site.urls
    ),
    # for media and static files
    re_path(r'^static/(?P<path>.*)$', serve, {'document_root': settings.STATIC_ROOT}),
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),



    # ==========================================
    # SOCIAL AUTHENTICATION
    # ==========================================

    path(
        'accounts/',
        include('allauth.urls')
    ),

    # ==========================================
    # HOMEPAGE
    # ==========================================

    path(
        '',
        home_view,
        name='home_view'
    ),

    # ==========================================
    # AUTHENTICATION
    # ==========================================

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

    # ==========================================
    # SOCIAL LOGIN / PROFILE COMPLETION
    # ==========================================

    path(
        'social-complete/',
        social_complete_view,
        name='social_complete_view'
    ),

    # ==========================================
    # ADMIN DASHBOARD
    # ==========================================

    path(
        'admin-dashboard/',
        admin_dashboard_view,
        name='admin_dashboard_view'
    ),

    # ==========================================
    # ADMIN USER MANAGEMENT
    # ==========================================

    path(
        'admin-dashboard/users/',
        user_management_view,
        name='user_management_view'
    ),

    path(
        'admin-dashboard/users/<int:id>/',
        user_detail_view,
        name='user_detail_view'
    ),

    path(
        'admin-dashboard/users/toggle-status/<int:id>/',
        toggle_user_status_view,
        name='toggle_user_status_view'
    ),

    # ==========================================
    # ADMIN CATEGORY MANAGEMENT
    # ==========================================

    path(
        'admin-dashboard/categories/',
        category_management_view,
        name='category_management_view'
    ),

    path(
        'admin-dashboard/categories/add/',
        add_category_view,
        name='add_category_view'
    ),

    path(
        'admin-dashboard/categories/edit/<int:id>/',
        edit_category_view,
        name='edit_category_view'
    ),

    path(
        'admin-dashboard/categories/delete/<int:id>/',
        delete_category_view,
        name='delete_category_view'
    ),

    # ==========================================
    # ADMIN JOB MANAGEMENT
    # ==========================================

    path(
        'admin-dashboard/jobs/',
        admin_job_management_view,
        name='admin_job_management_view'
    ),

    path(
        'admin-dashboard/jobs/delete/<int:id>/',
        admin_delete_job_view,
        name='admin_delete_job_view'
    ),

    # ==========================================
    # ADMIN APPLICATION MANAGEMENT
    # ==========================================

    path(
        'admin-dashboard/applications/',
        admin_application_management_view,
        name='admin_application_management_view'
    ),

    path(
        'admin-dashboard/applications/update-status/<int:id>/',
        admin_update_application_status_view,
        name='admin_update_application_status_view'
    ),

    # ==========================================
    # USER DASHBOARD
    # ==========================================

    path(
        'dashboard/',
        dashboard_view,
        name='dashboard_view'
    ),

    # ==========================================
    # PROFILE MANAGEMENT
    # ==========================================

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

    # ==========================================
    # JOB BROWSING AND RECRUITER JOB MANAGEMENT
    # ==========================================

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

    # ==========================================
    # JOB APPLICATIONS
    # ==========================================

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

    # ==========================================
    # CANDIDATE MANAGEMENT
    # ==========================================

    path(
        'candidate-list/',
        candidate_list_view,
        name='candidate_list_view'
    ),

    # ==========================================
    # APPLICATION STATUS MANAGEMENT
    # ==========================================

    path(
        'update-application-status/<str:id>/',
        update_application_status_view,
        name='update_application_status_view'
    ),

]


# ==========================================
# MEDIA FILE CONFIGURATION
# ==========================================

if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
