from django.contrib import admin
from .models import (
    User,
    RecruiterProfileModel,
    SeekerProfileModel,
    CategoryModel,
    JobPostModel,
    ApplyJobModel,
)

admin.site.register(User)
admin.site.register(RecruiterProfileModel)
admin.site.register(SeekerProfileModel)
admin.site.register(CategoryModel)
admin.site.register(JobPostModel)
admin.site.register(ApplyJobModel)