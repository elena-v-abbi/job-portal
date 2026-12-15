from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    ROLE_CHOICES=(
        ('jobseeker','jobseeker'),
        ('recruiter','recruiter')
    )

    phone=models.CharField(max_length=12,unique=True)

    role=models.CharField(max_length=20,choices=ROLE_CHOICES)

class Jobseeker(models.Model):

    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="jobseeker_profile")

    location=models.CharField(max_length=100)

    date_of_birth = models.DateField(null=True, blank=True)

    skills = models.TextField()

    experience = models.TextField(blank=True)

    def __str__(self):

        return self.user.username

class Recruiter(models.Model):

    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="recruiter_profile")

    company_name=models.CharField(max_length=200)

    designation=models.CharField(max_length=200)

    def __str__(self):
        return self.user.username