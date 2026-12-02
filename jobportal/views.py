
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q, Count
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, get_user_model
from django.contrib import messages
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator

from .models import (
    User,
    RecruiterProfileModel,
    SeekerProfileModel,
    CategoryModel,
    JobPostModel,
    ApplyJobModel,
)
from .models import (
    User,
    RecruiterProfileModel,
    SeekerProfileModel,
    CategoryModel,
    JobPostModel,
    ApplyJobModel,
)

from .forms import (
    RegisterForm,
    RecruiterProfileUpdateForm,
    SeekerProfileUpdateForm,
    JobPostForm,
    ApplyJobForm,
)


# ==========================================
# HOME PAGE
# ==========================================

def home_view(request):

    if request.user.is_authenticated:

        if request.user.is_staff or request.user.is_superuser:
            return redirect('admin_dashboard_view')

        if request.user.user_type not in ['Seeker', 'Recruiter']:
            return redirect('social_complete_view')

    UserModel = get_user_model()
    today = timezone.localdate()

    latest_jobs = JobPostModel.objects.select_related(
        'category',
        'posted_by'
    ).filter(
        Q(deadline__gte=today) |
        Q(deadline__isnull=True)
    ).order_by('-id')[:8]

    category_data = CategoryModel.objects.all().order_by('name')

    total_jobs = JobPostModel.objects.filter(
        Q(deadline__gte=today) |
        Q(deadline__isnull=True)
    ).count()

    total_categories = category_data.count()
    total_users = UserModel.objects.count()

    context = {
        'latest_jobs': latest_jobs,
        'category_data': category_data,
        'total_jobs': total_jobs,
        'total_categories': total_categories,
        'total_users': total_users,
    }

    return render(request, 'home.html', context)


# ==========================================
# REGISTRATION
# ==========================================

def register_view(request):

    if request.user.is_authenticated:

        if request.user.is_staff or request.user.is_superuser:
            return redirect('admin_dashboard_view')

        if request.user.user_type not in ['Seeker', 'Recruiter']:
            return redirect('social_complete_view')

        return redirect('dashboard_view')

    if request.method == 'POST':

        form_data = RegisterForm(request.POST)

        if form_data.is_valid():

            form_data.save()

            messages.success(
                request,
                'Registration successful! Please login.'
            )

            return redirect('login_view')

    else:
        form_data = RegisterForm()

    context = {
        'form_data': form_data,
        'title': 'Register Page',
        'form_title': 'Create Your Account',
        'form_btn': 'Register Now',
    }

    return render(request, 'master/registration.html', context)


# ==========================================
# LOGIN
# ==========================================

def login_view(request):

    if request.user.is_authenticated:

        if request.user.is_staff or request.user.is_superuser:
            return redirect('admin_dashboard_view')

        if request.user.user_type not in ['Seeker', 'Recruiter']:
            return redirect('social_complete_view')

        return redirect('dashboard_view')

    if request.method == 'POST':

        form_data = AuthenticationForm(
            request,
            request.POST
        )

        if form_data.is_valid():

            user = form_data.get_user()

            login(request, user)

            messages.success(
                request,
                'Login successful! Welcome to NextGen Jobs.'
            )

            # ADMIN REDIRECT
            if user.is_staff or user.is_superuser:
                return redirect('admin_dashboard_view')

            # SEEKER / RECRUITER REDIRECT
            if user.user_type not in ['Seeker', 'Recruiter']:
                return redirect('social_complete_view')

            return redirect('dashboard_view')

        messages.error(
            request,
            'Invalid username or password.'
        )

    else:
        form_data = AuthenticationForm()

    context = {
        'form_data': form_data,
        'title': 'Login Page',
        'form_title': 'Welcome Back',
        'form_btn': 'Login',
    }

    return render(request, 'master/login.html', context)


# ==========================================
# ADMIN DASHBOARD
# ==========================================

@login_required
def admin_dashboard_view(request):

    # Only staff and superuser can access
    if not (
        request.user.is_staff or
        request.user.is_superuser
    ):

        messages.error(
            request,
            'You do not have permission to access the Admin Dashboard.'
        )

        return redirect('dashboard_view')

    today = timezone.localdate()

    # USER STATISTICS

    total_users = User.objects.count()

    total_seekers = User.objects.filter(
        user_type='Seeker'
    ).count()

    total_recruiters = User.objects.filter(
        user_type='Recruiter'
    ).count()

    total_admins = User.objects.filter(
        is_staff=True
    ).count()

    # JOB STATISTICS

    total_jobs = JobPostModel.objects.count()

    active_jobs = JobPostModel.objects.filter(
        Q(deadline__gte=today) |
        Q(deadline__isnull=True)
    ).count()

    expired_jobs = JobPostModel.objects.filter(
        deadline__lt=today
    ).count()

    # APPLICATION STATISTICS

    total_applications = ApplyJobModel.objects.count()

    pending_applications = ApplyJobModel.objects.filter(
        status='Pending'
    ).count()

    reviewed_applications = ApplyJobModel.objects.filter(
        status='Reviewed'
    ).count()

    shortlisted_applications = ApplyJobModel.objects.filter(
        status='Shortlisted'
    ).count()

    rejected_applications = ApplyJobModel.objects.filter(
        status='Rejected'
    ).count()

    hired_applications = ApplyJobModel.objects.filter(
        status='Hired'
    ).count()

    # CATEGORY STATISTICS

    total_categories = CategoryModel.objects.count()

    # RECENT USERS

    recent_users = User.objects.order_by(
        '-date_joined'
    )[:5]

    # RECENT JOBS

    recent_jobs = JobPostModel.objects.select_related(
        'category',
        'posted_by'
    ).order_by('-id')[:5]

    # RECENT APPLICATIONS

    recent_applications = ApplyJobModel.objects.select_related(
        'applied_by',
        'applied_by__seeker',
        'applied_job',
        'applied_job__category',
        'applied_job__posted_by'
    ).order_by('-id')[:5]

    context = {

        # USERS
        'total_users': total_users,
        'total_seekers': total_seekers,
        'total_recruiters': total_recruiters,
        'total_admins': total_admins,

        # JOBS
        'total_jobs': total_jobs,
        'active_jobs': active_jobs,
        'expired_jobs': expired_jobs,

        # APPLICATIONS
        'total_applications': total_applications,
        'pending_applications': pending_applications,
        'reviewed_applications': reviewed_applications,
        'shortlisted_applications': shortlisted_applications,
        'rejected_applications': rejected_applications,
        'hired_applications': hired_applications,

        # CATEGORIES
        'total_categories': total_categories,

        # RECENT DATA
        'recent_users': recent_users,
        'recent_jobs': recent_jobs,
        'recent_applications': recent_applications,

    }

    return render(
        request,
        'admin/dashboard.html',
        context
    )


# ==========================================
# DASHBOARD
# ==========================================

@login_required
def dashboard_view(request):

    # Admin redirect
    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    if request.user.user_type not in ['Seeker', 'Recruiter']:
        return redirect('social_complete_view')

    today = timezone.localdate()

    # SEEKER DASHBOARD

    if request.user.user_type == 'Seeker':

        seeker_data = SeekerProfileModel.objects.filter(
            seeker=request.user
        ).first()

        if not seeker_data:

            messages.warning(
                request,
                'Please complete your profile first.'
            )

            return redirect('update_profile_view')

        seeker_skill = seeker_data.skills_set or ''

        skill_list = [
            skill.strip()
            for skill in seeker_skill.split(',')
            if skill.strip()
        ]

        recommended_query = Q()

        for skill in skill_list:

            recommended_query |= (
                Q(title__icontains=skill) |
                Q(skills_set__icontains=skill) |
                Q(description__icontains=skill) |
                Q(category__name__icontains=skill)
            )

        if skill_list:

            recommended_jobs = JobPostModel.objects.filter(
                recommended_query
            ).filter(
                Q(deadline__gte=today) |
                Q(deadline__isnull=True)
            ).select_related(
                'category',
                'posted_by'
            ).distinct().order_by('-id')

        else:

            recommended_jobs = JobPostModel.objects.none()

        total_recommended_jobs = recommended_jobs.count()

        my_applications = ApplyJobModel.objects.filter(
            applied_by=seeker_data
        ).select_related(
            'applied_job',
            'applied_job__category',
            'applied_job__posted_by'
        ).order_by('-id')

        application_statistics = my_applications.aggregate(

            total=Count('id'),
            pending=Count('id', filter=Q(status='Pending')),
            reviewed=Count('id', filter=Q(status='Reviewed')),
            shortlisted=Count('id', filter=Q(status='Shortlisted')),
            rejected=Count('id', filter=Q(status='Rejected')),
            hired=Count('id', filter=Q(status='Hired')),
        )

        application_status_labels = [
            'Pending',
            'Reviewed',
            'Shortlisted',
            'Rejected',
            'Hired',
        ]

        application_status_values = [
            application_statistics['pending'],
            application_statistics['reviewed'],
            application_statistics['shortlisted'],
            application_statistics['rejected'],
            application_statistics['hired'],
        ]

        context = {

            'dashboard_type': 'Seeker',

            'total_applications': application_statistics['total'],
            'application_count': application_statistics['total'],

            'total_recommended_jobs': total_recommended_jobs,

            'recommended_jobs': recommended_jobs[:6],
            'job_data': recommended_jobs,

            'pending_applications': application_statistics['pending'],
            'reviewed_applications': application_statistics['reviewed'],
            'shortlisted_applications': application_statistics['shortlisted'],
            'rejected_applications': application_statistics['rejected'],
            'hired_applications': application_statistics['hired'],

            'application_status_labels': application_status_labels,
            'application_status_values': application_status_values,

            'recent_applications': my_applications[:5],
        }

    # RECRUITER DASHBOARD

    elif request.user.user_type == 'Recruiter':

        recruiter_data = RecruiterProfileModel.objects.filter(
            recruiter=request.user
        ).first()

        if not recruiter_data:

            messages.warning(
                request,
                'Please complete your company profile first.'
            )

            return redirect('update_profile_view')

        job_data = JobPostModel.objects.filter(
            posted_by=recruiter_data
        ).select_related(
            'category',
            'posted_by'
        ).annotate(
            applicant_count=Count('applied_job_info')
        ).order_by('-id')

        total_jobs = job_data.count()

        active_jobs = job_data.filter(
            Q(deadline__gte=today) |
            Q(deadline__isnull=True)
        ).count()

        expired_jobs = job_data.filter(
            deadline__lt=today
        ).count()

        applications = ApplyJobModel.objects.filter(
            applied_job__posted_by=recruiter_data
        )

        application_statistics = applications.aggregate(

            total=Count('id'),
            pending=Count('id', filter=Q(status='Pending')),
            reviewed=Count('id', filter=Q(status='Reviewed')),
            shortlisted=Count('id', filter=Q(status='Shortlisted')),
            rejected=Count('id', filter=Q(status='Rejected')),
            hired=Count('id', filter=Q(status='Hired')),
        )

        total_applicants = application_statistics['total']

        pending_applications = application_statistics['pending']
        reviewed_applications = application_statistics['reviewed']
        shortlisted_applications = application_statistics['shortlisted']
        rejected_applications = application_statistics['rejected']
        hired_applications = application_statistics['hired']

        recent_jobs = job_data[:5]

        recent_applications = applications.select_related(
            'applied_by',
            'applied_by__seeker',
            'applied_job'
        ).order_by('-id')[:5]

        job_statistics = job_data[:10]

        profile_fields = [
            recruiter_data.company_name,
            recruiter_data.address,
            recruiter_data.contact,
            recruiter_data.logo,
        ]

        completed_fields = sum(
            1 for field in profile_fields if field
        )

        profile_completion = int(
            (completed_fields / len(profile_fields)) * 100
        )

        application_status_labels = [
            'Pending',
            'Reviewed',
            'Shortlisted',
            'Rejected',
            'Hired',
        ]

        application_status_values = [
            pending_applications,
            reviewed_applications,
            shortlisted_applications,
            rejected_applications,
            hired_applications,
        ]

        context = {

            'dashboard_type': 'Recruiter',

            'job_data': job_data,
            'total_jobs': total_jobs,
            'active_jobs': active_jobs,
            'expired_jobs': expired_jobs,

            'total_applicants': total_applicants,
            'pending_applications': pending_applications,
            'reviewed_applications': reviewed_applications,
            'shortlisted_applications': shortlisted_applications,
            'rejected_applications': rejected_applications,
            'hired_applications': hired_applications,

            'application_status_labels': application_status_labels,
            'application_status_values': application_status_values,

            'recent_jobs': recent_jobs,
            'recent_applications': recent_applications,
            'job_statistics': job_statistics,

            'profile_completion': profile_completion,
            'completed_fields': completed_fields,
            'total_profile_fields': len(profile_fields),
        }

    else:

        messages.error(
            request,
            'Please select a valid account type.'
        )

        return redirect('social_complete_view')

    return render(request, 'dashboard.html', context)


# ==========================================
# LOGOUT
# ==========================================

@login_required
def logout_view(request):

    if request.method == 'POST':

        logout(request)

        messages.success(
            request,
            'You have logged out successfully.'
        )

        return redirect('login_view')

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    return redirect('dashboard_view')


# ==========================================
# PROFILE VIEW
# ==========================================

@login_required
def profile_view(request):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    if request.user.user_type not in ['Seeker', 'Recruiter']:
        return redirect('social_complete_view')

    profile_data = None

    if request.user.user_type == 'Seeker':

        profile_data = SeekerProfileModel.objects.filter(
            seeker=request.user
        ).first()

    elif request.user.user_type == 'Recruiter':

        profile_data = RecruiterProfileModel.objects.filter(
            recruiter=request.user
        ).first()

    context = {
        'profile_data': profile_data,
    }

    return render(request, 'profile.html', context)


# ==========================================
# UPDATE PROFILE
# ==========================================

@login_required
def update_profile_view(request):

    current_user = request.user

    if current_user.is_staff or current_user.is_superuser:
        return redirect('admin_dashboard_view')

    if current_user.user_type == 'Recruiter':

        profile_data = RecruiterProfileModel.objects.filter(
            recruiter=current_user
        ).first()

        if request.method == 'POST':

            form_data = RecruiterProfileUpdateForm(
                request.POST,
                request.FILES,
                instance=profile_data
            )

            if form_data.is_valid():

                data = form_data.save(commit=False)
                data.recruiter = current_user
                data.save()

                messages.success(
                    request,
                    'Company profile updated successfully.'
                )

                return redirect('profile_view')

        else:

            form_data = RecruiterProfileUpdateForm(
                instance=profile_data
            )

    elif current_user.user_type == 'Seeker':

        profile_data = SeekerProfileModel.objects.filter(
            seeker=current_user
        ).first()

        if request.method == 'POST':

            form_data = SeekerProfileUpdateForm(
                request.POST,
                request.FILES,
                instance=profile_data
            )

            if form_data.is_valid():

                data = form_data.save(commit=False)
                data.seeker = current_user
                data.save()

                current_user.display_name = data.name
                current_user.mobile_number = data.contact

                current_user.save(
                    update_fields=[
                        'display_name',
                        'mobile_number'
                    ]
                )

                messages.success(
                    request,
                    'Profile updated successfully.'
                )

                return redirect('profile_view')

        else:

            form_data = SeekerProfileUpdateForm(
                instance=profile_data
            )

    else:

        return redirect('social_complete_view')

    context = {
        'form_data': form_data,
        'title': 'Update Profile Info Page',
        'form_title': 'Update Profile Information',
        'form_btn': 'Update Profile',
    }

    return render(
        request,
        'master/base-form.html',
        context
    )


# ==========================================
# BROWSE JOBS
# ==========================================

def browse_job_view(request):

    current_user = request.user
    today = timezone.localdate()

    search_query = (
        request.GET.get('search_query')
        or request.GET.get('q')
        or ''
    ).strip()

    selected_category = request.GET.get(
        'category',
        ''
    ).strip()

    selected_category_id = (
        int(selected_category)
        if selected_category.isdigit()
        else None
    )

    job_data = JobPostModel.objects.select_related(
        'category',
        'posted_by'
    ).all()

    if current_user.is_authenticated:

        if current_user.is_staff or current_user.is_superuser:
            return redirect('admin_dashboard_view')

        if current_user.user_type not in ['Seeker', 'Recruiter']:
            return redirect('social_complete_view')

        if current_user.user_type == 'Recruiter':

            recruiter_data = RecruiterProfileModel.objects.filter(
                recruiter=current_user
            ).first()

            if not recruiter_data:

                messages.warning(
                    request,
                    'Please complete your company profile first.'
                )

                return redirect('update_profile_view')

            job_data = job_data.filter(
                posted_by=recruiter_data
            )

    if search_query:

        job_data = job_data.filter(
            Q(title__icontains=search_query) |
            Q(category__name__icontains=search_query) |
            Q(posted_by__company_name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(skills_set__icontains=search_query)
        )

    if selected_category_id is not None:

        job_data = job_data.filter(
            category_id=selected_category_id
        )

    job_data = job_data.order_by('-id')

    category_data = CategoryModel.objects.all()

    context = {
        'job_data': job_data,
        'category_data': category_data,
        'search_query': search_query,
        'selected_category': selected_category,
        'selected_category_id': selected_category_id,
        'today': today,
    }

    return render(request, 'browse-jobs.html', context)


# ==========================================
# JOB DETAILS
# ==========================================

def job_details_view(request, id):

    today = timezone.localdate()

    job = get_object_or_404(
        JobPostModel.objects.select_related(
            'category',
            'posted_by'
        ),
        id=id
    )

    already_applied = False

    if request.user.is_authenticated:

        if request.user.is_staff or request.user.is_superuser:
            return redirect('admin_dashboard_view')

        if request.user.user_type not in ['Seeker', 'Recruiter']:
            return redirect('social_complete_view')

        if request.user.user_type == 'Seeker':

            seeker_profile = SeekerProfileModel.objects.filter(
                seeker=request.user
            ).first()

            if seeker_profile:

                already_applied = ApplyJobModel.objects.filter(
                    applied_by=seeker_profile,
                    applied_job=job
                ).exists()

    context = {
        'job': job,
        'title': 'Job Details',
        'already_applied': already_applied,
        'today': today,
    }

    return render(request, 'job-details.html', context)


# ==========================================
# POST JOB
# ==========================================

@login_required
def post_job_view(request):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    if request.user.user_type not in ['Seeker', 'Recruiter']:
        return redirect('social_complete_view')

    if request.user.user_type != 'Recruiter':

        messages.error(
            request,
            'Only recruiters can post jobs.'
        )

        return redirect('browse_job_view')

    recruiter_data = RecruiterProfileModel.objects.filter(
        recruiter=request.user
    ).first()

    if not recruiter_data:

        messages.warning(
            request,
            'Please complete your company profile first.'
        )

        return redirect('update_profile_view')

    if request.method == 'POST':

        form_data = JobPostForm(
            request.POST,
            request.FILES
        )

        if form_data.is_valid():

            data = form_data.save(commit=False)
            data.posted_by = recruiter_data
            data.save()

            messages.success(
                request,
                'Job posted successfully.'
            )

            return redirect('browse_job_view')

    else:

        form_data = JobPostForm()

    context = {
        'form_data': form_data,
        'form': form_data,
        'title': 'Post Job Page',
        'form_title': 'Post a New Job',
        'form_btn': 'Post Job',
    }

    return render(request, 'post-job.html', context)


# ==========================================
# UPDATE JOB
# ==========================================

@login_required
def update_job_view(request, id):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    if request.user.user_type not in ['Seeker', 'Recruiter']:
        return redirect('social_complete_view')

    if request.user.user_type != 'Recruiter':

        messages.error(
            request,
            'Permission denied.'
        )

        return redirect('browse_job_view')

    recruiter_data = RecruiterProfileModel.objects.filter(
        recruiter=request.user
    ).first()

    if not recruiter_data:

        messages.warning(
            request,
            'Please complete your company profile first.'
        )

        return redirect('update_profile_view')

    job = get_object_or_404(
        JobPostModel,
        id=id,
        posted_by=recruiter_data
    )

    if request.method == 'POST':

        form_data = JobPostForm(
            request.POST,
            request.FILES,
            instance=job
        )

        if form_data.is_valid():

            data = form_data.save(commit=False)
            data.posted_by = recruiter_data
            data.save()

            messages.success(
                request,
                'Job updated successfully.'
            )

            return redirect('browse_job_view')

    else:

        form_data = JobPostForm(
            instance=job
        )

    context = {
        'form_data': form_data,
        'title': 'Update Job Page',
        'form_title': 'Update Job Information',
        'form_btn': 'Update Job',
    }

    return render(request, 'master/base-form.html', context)


# ==========================================
# DELETE JOB
# ==========================================

@login_required
@require_POST
def delete_job_view(request, id):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    if request.user.user_type not in ['Seeker', 'Recruiter']:
        return redirect('social_complete_view')

    if request.user.user_type != 'Recruiter':

        messages.error(
            request,
            'Permission denied.'
        )

        return redirect('browse_job_view')

    recruiter_data = RecruiterProfileModel.objects.filter(
        recruiter=request.user
    ).first()

    if not recruiter_data:

        messages.error(
            request,
            'Recruiter profile not found.'
        )

        return redirect('update_profile_view')

    job = get_object_or_404(
        JobPostModel,
        id=id,
        posted_by=recruiter_data
    )

    job.delete()

    messages.success(
        request,
        'Job deleted successfully.'
    )

    return redirect('browse_job_view')


# ==========================================
# APPLY JOB
# ==========================================

@login_required
def apply_job_view(request, id):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    if request.user.user_type not in ['Seeker', 'Recruiter']:
        return redirect('social_complete_view')

    if request.user.user_type != 'Seeker':

        messages.error(
            request,
            'Only job seekers can apply for jobs.'
        )

        return redirect('browse_job_view')

    seeker_profile = SeekerProfileModel.objects.filter(
        seeker=request.user
    ).first()

    if not seeker_profile:

        messages.warning(
            request,
            'Please complete your profile first.'
        )

        return redirect('update_profile_view')

    job = get_object_or_404(
        JobPostModel.objects.select_related(
            'category',
            'posted_by'
        ),
        id=id
    )

    today = timezone.localdate()

    if job.deadline and job.deadline < today:

        messages.error(
            request,
            'The application deadline for this job has passed.'
        )

        return redirect('job_details_view', id=job.id)

    already_applied = ApplyJobModel.objects.filter(
        applied_by=seeker_profile,
        applied_job=job
    ).exists()

    if already_applied:

        messages.warning(
            request,
            'You have already applied for this job.'
        )

        return redirect('job_details_view', id=job.id)

    if request.method == 'POST':

        form = ApplyJobForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            application = form.save(commit=False)

            application.applied_by = seeker_profile
            application.applied_job = job

            application.save()

            messages.success(
                request,
                'Application submitted successfully!'
            )

            return redirect('my_application_view')

    else:

        form = ApplyJobForm()

    context = {
        'form': form,
        'job': job,
        'title': 'Apply for Job',
    }

    return render(request, 'apply-job.html', context)


# ==========================================
# MY APPLICATIONS
# ==========================================

@login_required
def my_application(request):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    if request.user.user_type not in ['Seeker', 'Recruiter']:
        return redirect('social_complete_view')

    if request.user.user_type != 'Seeker':

        messages.error(
            request,
            'Only job seekers can view their applications.'
        )

        return redirect('dashboard_view')

    seeker_profile = SeekerProfileModel.objects.filter(
        seeker=request.user
    ).first()

    if not seeker_profile:

        messages.warning(
            request,
            'Please complete your profile first.'
        )

        return redirect('update_profile_view')

    my_applications = ApplyJobModel.objects.filter(
        applied_by=seeker_profile
    ).select_related(
        'applied_job',
        'applied_job__category',
        'applied_job__posted_by'
    ).order_by('-id')

    context = {
        'application_list': my_applications,
        'title': 'My Application Page',
    }

    return render(request, 'my-applications.html', context)


# ==========================================
# CANDIDATE LIST
# ==========================================

@login_required
def candidate_list_view(request):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    if request.user.user_type not in ['Seeker', 'Recruiter']:
        return redirect('social_complete_view')

    if request.user.user_type != 'Recruiter':

        messages.error(
            request,
            'Only recruiters can view candidates.'
        )

        return redirect('dashboard_view')

    recruiter_data = RecruiterProfileModel.objects.filter(
        recruiter=request.user
    ).first()

    if not recruiter_data:

        messages.warning(
            request,
            'Please complete your company profile first.'
        )

        return redirect('update_profile_view')

    candidate_data = ApplyJobModel.objects.filter(
        applied_job__posted_by=recruiter_data
    ).select_related(
        'applied_by',
        'applied_by__seeker',
        'applied_job',
        'applied_job__category'
    ).order_by('-id')

    candidate_statistics = candidate_data.aggregate(

        total=Count('id'),
        pending=Count('id', filter=Q(status='Pending')),
        reviewed=Count('id', filter=Q(status='Reviewed')),
        shortlisted=Count('id', filter=Q(status='Shortlisted')),
        rejected=Count('id', filter=Q(status='Rejected')),
        hired=Count('id', filter=Q(status='Hired')),
    )

    context = {

        'candidate_data': candidate_data,

        'total_applicants': candidate_statistics['total'],

        'pending_applications': candidate_statistics['pending'],
        'reviewed_applications': candidate_statistics['reviewed'],
        'shortlisted_applications': candidate_statistics['shortlisted'],
        'rejected_applications': candidate_statistics['rejected'],
        'hired_applications': candidate_statistics['hired'],

        'title': 'Candidate Management',
    }

    return render(request, 'candidate-list.html', context)


# ==========================================
# UPDATE APPLICATION STATUS
# ==========================================

@login_required
@require_POST
def update_application_status_view(request, id):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    if request.user.user_type not in ['Seeker', 'Recruiter']:
        return redirect('social_complete_view')

    if request.user.user_type != 'Recruiter':

        messages.error(
            request,
            'Only recruiters can update application status.'
        )

        return redirect('dashboard_view')

    recruiter_data = RecruiterProfileModel.objects.filter(
        recruiter=request.user
    ).first()

    if not recruiter_data:

        messages.error(
            request,
            'Recruiter profile not found.'
        )

        return redirect('update_profile_view')

    application = get_object_or_404(
        ApplyJobModel.objects.select_related('applied_job'),
        id=id,
        applied_job__posted_by=recruiter_data
    )

    new_status = request.POST.get('status', '').strip()

    valid_statuses = dict(
        ApplyJobModel.APPLICATION_STATUS
    )

    if new_status not in valid_statuses:

        messages.error(
            request,
            'Invalid application status selected.'
        )

        return redirect('candidate_list_view')

    application.status = new_status

    application.save(update_fields=['status'])

    messages.success(
        request,
        f'Application status updated to {valid_statuses[new_status]}.'
    )

    return redirect('candidate_list_view')


# ==========================================
# GOOGLE SOCIAL LOGIN - COMPLETE PROFILE
# ==========================================

@login_required
def social_complete_view(request):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard_view')

    if request.user.user_type in ['Seeker', 'Recruiter']:
        return redirect('dashboard_view')

    if request.method == 'POST':

        user_type = request.POST.get(
            'user_type',
            ''
        ).strip()

        if user_type not in ['Seeker', 'Recruiter']:

            messages.error(
                request,
                'Please select a valid account type.'
            )

            return redirect('social_complete_view')

        current_user = request.user

        current_user.user_type = user_type

        current_user.save(
            update_fields=['user_type']
        )

        # CREATE SEEKER PROFILE

        if user_type == 'Seeker':

            SeekerProfileModel.objects.get_or_create(
                seeker=current_user,
                defaults={
                    'name': (
                        current_user.display_name
                        or current_user.username
                    ),
                    'contact': current_user.mobile_number,
                }
            )

        # CREATE RECRUITER PROFILE

        elif user_type == 'Recruiter':

            RecruiterProfileModel.objects.get_or_create(
                recruiter=current_user,
                defaults={
                    'company_name': (
                        current_user.display_name
                        or current_user.username
                    ),
                    'contact': current_user.mobile_number,
                }
            )

        messages.success(
            request,
            'Your account setup is complete! Welcome to NextGen Jobs.'
        )

        return redirect('dashboard_view')

    return render(
        request,
        'social_complete.html'
    )


# ==========================================
# ADMIN USER MANAGEMENT
# ==========================================

@login_required
def user_management_view(request):

    # ADMIN PERMISSION CHECK
    if not (request.user.is_staff or request.user.is_superuser):

        messages.error(
            request,
            'You do not have permission to manage users.'
        )

        return redirect('dashboard_view')

    # GET FILTER VALUES
    search_query = request.GET.get('q', '').strip()
    selected_type = request.GET.get('user_type', '').strip()
    selected_status = request.GET.get('status', '').strip()

    # BASE QUERYSET
    users = User.objects.all().order_by('-date_joined')

    # SEARCH
    if search_query:

        users = users.filter(
            Q(username__icontains=search_query) |
            Q(display_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(mobile_number__icontains=search_query)
        )

    # USER TYPE FILTER
    if selected_type == 'Seeker':

        users = users.filter(user_type='Seeker')

    elif selected_type == 'Recruiter':

        users = users.filter(user_type='Recruiter')

    elif selected_type == 'Admin':

        users = users.filter(is_staff=True)

    # ACCOUNT STATUS FILTER
    if selected_status == 'Active':

        users = users.filter(is_active=True)

    elif selected_status == 'Inactive':

        users = users.filter(is_active=False)

    # STATISTICS
    total_users = User.objects.count()

    total_seekers = User.objects.filter(
        user_type='Seeker'
    ).count()

    total_recruiters = User.objects.filter(
        user_type='Recruiter'
    ).count()

    total_admins = User.objects.filter(
        is_staff=True
    ).count()

    active_users = User.objects.filter(
        is_active=True
    ).count()

    inactive_users = User.objects.filter(
        is_active=False
    ).count()

    # PAGINATION
    paginator = Paginator(users, 10)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {

        'users': page_obj,
        'page_obj': page_obj,

        # SEARCH AND FILTER
        'search_query': search_query,
        'selected_type': selected_type,
        'selected_status': selected_status,

        # STATISTICS
        'total_users': total_users,
        'total_seekers': total_seekers,
        'total_recruiters': total_recruiters,
        'total_admins': total_admins,
        'active_users': active_users,
        'inactive_users': inactive_users,

    }

    return render(
        request,
        'admin/user-management.html',
        context
    )


# ==========================================
# ADMIN USER STATUS UPDATE
# ==========================================

@login_required
@require_POST
def toggle_user_status_view(request, id):

    # ADMIN PERMISSION CHECK
    if not (request.user.is_staff or request.user.is_superuser):

        messages.error(
            request,
            'You do not have permission to manage users.'
        )

        return redirect('dashboard_view')

    target_user = get_object_or_404(
        User,
        id=id
    )

    # PREVENT SELF DEACTIVATION
    if target_user.id == request.user.id:

        messages.error(
            request,
            'You cannot deactivate your own account.'
        )

        return redirect('user_management_view')

    # ONLY SUPERUSER CAN MANAGE STAFF ACCOUNTS
    if target_user.is_staff and not request.user.is_superuser:

        messages.error(
            request,
            'Only a superuser can change an admin account status.'
        )

        return redirect('user_management_view')

    # PREVENT SUPERUSER STATUS CHANGE
    if target_user.is_superuser:

        messages.error(
            request,
            'Superuser account status cannot be changed here.'
        )

        return redirect('user_management_view')

    # TOGGLE ACCOUNT STATUS
    target_user.is_active = not target_user.is_active

    target_user.save(
        update_fields=['is_active']
    )

    if target_user.is_active:

        messages.success(
            request,
            f'{target_user.username} account activated successfully.'
        )

    else:

        messages.success(
            request,
            f'{target_user.username} account deactivated successfully.'
        )

    return redirect('user_management_view')

# ==========================================
# ADMIN USER DETAILS
# ==========================================

@login_required
def user_detail_view(request, id):

    # ADMIN PERMISSION CHECK
    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(
            request,
            'You do not have permission to view user details.'
        )
        return redirect('dashboard_view')

    # GET SELECTED USER
    target_user = get_object_or_404(User, id=id)

    context = {
        'target_user': target_user,
    }

    return render(
        request,
        'admin/user-detail.html',
        context
    )



# ==========================================
# ADMIN CATEGORY MANAGEMENT
# ==========================================

@login_required
def category_management_view(request):

    # ADMIN PERMISSION CHECK
    if not (request.user.is_staff or request.user.is_superuser):

        messages.error(
            request,
            'You do not have permission to manage categories.'
        )

        return redirect('dashboard_view')

    # CATEGORY LIST WITH JOB COUNT
    categories = CategoryModel.objects.annotate(
        job_count=Count('jobpostmodel')
    ).order_by('name')

    context = {
        'categories': categories,
        'total_categories': categories.count(),
    }

    return render(
        request,
        'admin/category-management.html',
        context
    )


# ==========================================
# ADD CATEGORY
# ==========================================

@login_required
@require_POST
def add_category_view(request):

    if not (request.user.is_staff or request.user.is_superuser):

        messages.error(
            request,
            'You do not have permission to add categories.'
        )

        return redirect('dashboard_view')

    category_name = request.POST.get('name', '').strip()

    if not category_name:

        messages.error(
            request,
            'Category name cannot be empty.'
        )

    elif CategoryModel.objects.filter(
        name__iexact=category_name
    ).exists():

        messages.warning(
            request,
            'This category already exists.'
        )

    else:

        CategoryModel.objects.create(
            name=category_name
        )

        messages.success(
            request,
            'Category added successfully.'
        )

    return redirect('category_management_view')


# ==========================================
# EDIT CATEGORY
# ==========================================

@login_required
@require_POST
def edit_category_view(request, id):

    if not (request.user.is_staff or request.user.is_superuser):

        messages.error(
            request,
            'You do not have permission to edit categories.'
        )

        return redirect('dashboard_view')

    category = get_object_or_404(
        CategoryModel,
        id=id
    )

    category_name = request.POST.get('name', '').strip()

    if not category_name:

        messages.error(
            request,
            'Category name cannot be empty.'
        )

    elif CategoryModel.objects.filter(
        name__iexact=category_name
    ).exclude(id=id).exists():

        messages.warning(
            request,
            'This category already exists.'
        )

    else:

        category.name = category_name

        category.save()

        messages.success(
            request,
            'Category updated successfully.'
        )

    return redirect('category_management_view')


# ==========================================
# DELETE CATEGORY
# ==========================================

@login_required
@require_POST
def delete_category_view(request, id):

    if not (request.user.is_staff or request.user.is_superuser):

        messages.error(
            request,
            'You do not have permission to delete categories.'
        )

        return redirect('dashboard_view')

    category = get_object_or_404(
        CategoryModel,
        id=id
    )

    category_name = category.name

    # PREVENT DELETION IF JOBS ARE USING CATEGORY
    if JobPostModel.objects.filter(
        category=category
    ).exists():

        messages.error(
            request,
            f'"{category_name}" cannot be deleted because jobs are using this category.'
        )

    else:

        category.delete()

        messages.success(
            request,
            f'"{category_name}" deleted successfully.'
        )

    return redirect('category_management_view')



# ==========================================
# DELETE CATEGORY
# ==========================================

@login_required
@require_POST
def delete_category_view(request, id):

    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, 'You do not have permission to delete categories.')
        return redirect('dashboard_view')

    category = get_object_or_404(CategoryModel, id=id)

    category_name = category.name

    # Check whether jobs are using this category
    if JobPostModel.objects.filter(category=category).exists():

        messages.error(
            request,
            f'"{category_name}" cannot be deleted because jobs are using this category.'
        )

    else:

        category.delete()

        messages.success(
            request,
            f'"{category_name}" deleted successfully.'
        )

    return redirect('category_management_view')


# ==========================================
# ADMIN JOB MANAGEMENT
# ==========================================

@login_required
def admin_job_management_view(request):

    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, 'You do not have permission to manage jobs.')
        return redirect('dashboard_view')

    today = timezone.localdate()

    search_query = request.GET.get('q', '').strip()
    selected_category = request.GET.get('category', '').strip()
    selected_status = request.GET.get('status', '').strip()

    jobs = JobPostModel.objects.select_related(
        'category',
        'posted_by'
    ).annotate(
        applicant_count=Count('applied_job_info')
    ).order_by('-id')

    # SEARCH
    if search_query:
        jobs = jobs.filter(
            Q(title__icontains=search_query) |
            Q(category__name__icontains=search_query) |
            Q(posted_by__company_name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # CATEGORY FILTER
    if selected_category.isdigit():
        jobs = jobs.filter(category_id=int(selected_category))

    # JOB STATUS FILTER
    if selected_status == 'Active':
        jobs = jobs.filter(
            Q(deadline__gte=today) |
            Q(deadline__isnull=True)
        )

    elif selected_status == 'Expired':
        jobs = jobs.filter(deadline__lt=today)

    # STATISTICS
    total_jobs = JobPostModel.objects.count()

    active_jobs = JobPostModel.objects.filter(
        Q(deadline__gte=today) |
        Q(deadline__isnull=True)
    ).count()

    expired_jobs = JobPostModel.objects.filter(
        deadline__lt=today
    ).count()

    total_applicants = ApplyJobModel.objects.count()

    categories = CategoryModel.objects.order_by('name')

    # PAGINATION
    paginator = Paginator(jobs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'jobs': page_obj,
        'page_obj': page_obj,

        'total_jobs': total_jobs,
        'active_jobs': active_jobs,
        'expired_jobs': expired_jobs,
        'total_applicants': total_applicants,

        'categories': categories,

        'search_query': search_query,
        'selected_category': selected_category,
        'selected_status': selected_status,

        'today': today,
    }

    return render(
        request,
        'admin/job-management.html',
        context
    )


# ==========================================
# ADMIN DELETE JOB
# ==========================================

@login_required
@require_POST
def admin_delete_job_view(request, id):

    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, 'You do not have permission to delete jobs.')
        return redirect('dashboard_view')

    job = get_object_or_404(JobPostModel, id=id)

    # Prevent accidental deletion of jobs with applications
    if ApplyJobModel.objects.filter(applied_job=job).exists():

        messages.error(
            request,
            'This job cannot be deleted because applications are associated with it.'
        )

    else:

        job_title = job.title
        job.delete()

        messages.success(
            request,
            f'"{job_title}" deleted successfully.'
        )

    return redirect('admin_job_management_view')


# ==========================================
# ADMIN APPLICATION MANAGEMENT
# ==========================================

@login_required
def admin_application_management_view(request):

    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(
            request,
            'You do not have permission to manage applications.'
        )
        return redirect('dashboard_view')

    search_query = request.GET.get('q', '').strip()
    selected_status = request.GET.get('status', '').strip()

    applications = ApplyJobModel.objects.select_related(
        'applied_by',
        'applied_by__seeker',
        'applied_job',
        'applied_job__category',
        'applied_job__posted_by'
    ).order_by('-id')

    # SEARCH
    if search_query:
        applications = applications.filter(
            Q(applied_by__name__icontains=search_query) |
            Q(applied_by__seeker__username__icontains=search_query) |
            Q(applied_by__seeker__email__icontains=search_query) |
            Q(applied_job__title__icontains=search_query) |
            Q(applied_job__posted_by__company_name__icontains=search_query)
        )

    # STATUS FILTER
    if selected_status in dict(ApplyJobModel.APPLICATION_STATUS):
        applications = applications.filter(status=selected_status)

    # STATISTICS
    total_applications = ApplyJobModel.objects.count()

    pending_applications = ApplyJobModel.objects.filter(
        status='Pending'
    ).count()

    reviewed_applications = ApplyJobModel.objects.filter(
        status='Reviewed'
    ).count()

    shortlisted_applications = ApplyJobModel.objects.filter(
        status='Shortlisted'
    ).count()

    rejected_applications = ApplyJobModel.objects.filter(
        status='Rejected'
    ).count()

    hired_applications = ApplyJobModel.objects.filter(
        status='Hired'
    ).count()

    # PAGINATION
    paginator = Paginator(applications, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'applications': page_obj,
        'page_obj': page_obj,

        'total_applications': total_applications,
        'pending_applications': pending_applications,
        'reviewed_applications': reviewed_applications,
        'shortlisted_applications': shortlisted_applications,
        'rejected_applications': rejected_applications,
        'hired_applications': hired_applications,

        'status_choices': ApplyJobModel.APPLICATION_STATUS,

        'search_query': search_query,
        'selected_status': selected_status,
    }

    return render(
        request,
        'admin/application-management.html',
        context
    )


# ==========================================
# ADMIN UPDATE APPLICATION STATUS
# ==========================================

@login_required
@require_POST
def admin_update_application_status_view(request, id):

    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(
            request,
            'You do not have permission to update applications.'
        )
        return redirect('dashboard_view')

    application = get_object_or_404(
        ApplyJobModel,
        id=id
    )

    new_status = request.POST.get('status', '').strip()

    valid_statuses = dict(
        ApplyJobModel.APPLICATION_STATUS
    )

    if new_status not in valid_statuses:

        messages.error(
            request,
            'Invalid application status selected.'
        )

    else:

        application.status = new_status

        application.save(
            update_fields=['status']
        )

        messages.success(
            request,
            f'Application status updated to {valid_statuses[new_status]}.'
        )

    return redirect('admin_application_management_view')
