"""
URL configuration for job_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accounts.views import RegisterView,JobSeekerProfileView,RecruiterProfileView
from rest_framework.authtoken.views import obtain_auth_token
from accounts.views import JobSeekerProfileDetailView,RecruiterProfileDetailView
urlpatterns = [
    path('admin/', admin.site.urls),

    #accounts
    path('register/',RegisterView.as_view()),
    path('jobseeker/profile/', JobSeekerProfileView.as_view()),
    path('recruiter/profile/', RecruiterProfileView.as_view()),
    path('login/', obtain_auth_token),
    path('jobseeker/profile/detail/', JobSeekerProfileDetailView.as_view()),
    path('recruiter/profile/detail/', RecruiterProfileDetailView.as_view()),

]
