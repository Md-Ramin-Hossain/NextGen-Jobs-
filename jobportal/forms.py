
from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.utils import timezone

from jobportal.models import (
    User,
    RecruiterProfileModel,
    SeekerProfileModel,
    JobPostModel,
    ApplyJobModel,
)
from jobportal.models import (
    User,
    RecruiterProfileModel,
    SeekerProfileModel,
    CategoryModel,
    JobPostModel,
    ApplyJobModel,
)



# =====================================
# Registration Form
# =====================================

class RegisterForm(UserCreationForm):

    mobile_number = forms.CharField(
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={
            'type': 'tel',
            'class': 'form-control',
            'placeholder': 'Enter your mobile number'
        })
    )
    username = forms.CharField(
    label="Username",
    max_length=15,
    required=True,
    help_text="Enter a username using letters, numbers, or @ . + - _ (maximum 15 characters).",
    error_messages={
        'required': 'Please enter your username.',
        'max_length': 'Username cannot exceed 150 characters.',
    },
    widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Choose a username'
    })
)

    class Meta:
        model = User

        fields = [
            'username',
            'display_name',
            'email',
            'mobile_number',
            'user_type',
            'password1',
            'password2'
        ]

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter username'
            }),

            'display_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),

            'user_type': forms.Select(attrs={
                'class': 'form-select account-type-select'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['user_type'].label = 'Choose Account Type'
        self.fields['user_type'].choices = [
            ('', 'Select your account type'),
            ('Seeker', 'Job Seeker - Looking for a job'),
            ('Recruiter', 'Recruiter - Hiring employees'),
        ]
        self.fields['user_type'].required = True

        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Create a password'
        })

        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm your password'
        })


# =====================================
# Seeker Profile Update Form
# =====================================

class SeekerProfileUpdateForm(forms.ModelForm):

    class Meta:
        model = SeekerProfileModel
        exclude = ['seeker']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your name'
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter your address'
            }),

            'contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter contact number'
            }),

            'profile_image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'skills_set': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter your skills'
            }),
        }


# =====================================
# Recruiter Profile Update Form
# =====================================

class RecruiterProfileUpdateForm(forms.ModelForm):

    class Meta:
        model = RecruiterProfileModel
        exclude = ['recruiter']

        widgets = {
            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter company name'
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter company address'
            }),

            'contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter company contact number'
            }),

            'logo': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }



# =====================================
# Job Post Form
# =====================================

class JobPostForm(forms.ModelForm):

    category = forms.ModelChoiceField(
        queryset=CategoryModel.objects.none(),
        required=True,
        empty_label='Select a job category',
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )

    class Meta:
        model = JobPostModel
        exclude = ['posted_by']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter job title'
            }),

            'number_of_openings': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Number of openings',
                'min': '1'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Write job description'
            }),

            'skills_set': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Python, Django, HTML, CSS'
            }),

            'deadline': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'salary': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter monthly salary',
                'min': '0'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['category'].queryset = (
            CategoryModel.objects.order_by('name')
        )

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if not title or not title.strip():
            raise forms.ValidationError(
                'Job title is required.'
            )

        return title.strip()

    def clean_number_of_openings(self):
        openings = self.cleaned_data.get('number_of_openings')

        if openings is not None and openings < 1:
            raise forms.ValidationError(
                'Number of openings must be at least 1.'
            )

        return openings

    def clean_salary(self):
        salary = self.cleaned_data.get('salary')

        if salary is not None and salary < 0:
            raise forms.ValidationError(
                'Salary cannot be negative.'
            )

        return salary

    def clean_deadline(self):
        deadline = self.cleaned_data.get('deadline')

        if deadline and deadline < timezone.localdate():
            raise forms.ValidationError(
                'Deadline cannot be in the past.'
            )

        return deadline



# =====================================
# Apply Job Form
# =====================================

class ApplyJobForm(forms.ModelForm):

    class Meta:
        model = ApplyJobModel
        fields = ['resume']

        widgets = {
            'resume': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf,.doc,.docx'
            }),
        }
