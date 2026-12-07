"""
URL configuration for internsrizz project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from interns_app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_page, name="homepage"),
    path('home-page/', home_page, name="homepage"),
    path('signup-view/', signup_view, name="signup_view"),
    path('login-view/', login_view, name="login_view"), 
    path('profile-setup/', profile_setup, name="profile_setup"),
    path("job-feed/", job_feed, name="job_feed"),
    path("swipe-job/", swipe_job, name="swipe_job"),
    path("profile/", profile_view, name="profile_view"),
    path("saved-jobs/", saved_jobs_view, name="saved_jobs_view"),
    path("interested-jobs/", interested_jobs, name="interested_jobs"),
    path("interested-jobs-del/<int:job_id>/", interested_jobs_del, name="interested_jobs_del"),
    path("edit-profile/", edit_profile, name="edit_profile"),
    path('dashboard-for-recruiters/', rec_dashboard, name='rec_dashboard'),
    path('recruiter/login/', rec_login, name='rec_login'),
    path('recruiter/signup/', rec_signup, name='rec_signup'),
    path('recruiter/post_job/', post_job, name='post_job'),
    path('rem_saved_jobs/<int:saved_job_id>/',rem_saved_jobs , name='rem_saved_jobs'),
    path('job_swipe_decision/', job_swipe_decision , name='job_swipe_decision'),
    path('logout/', logout_view, name="logout_view"),
    path('app-prev/', application_prev, name="application_prev"),
    path('app-submit/', app_submit, name='app_submit')
]
