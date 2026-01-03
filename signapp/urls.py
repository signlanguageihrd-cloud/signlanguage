"""
URL configuration for signlanguage project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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

from signapp.views import *

urlpatterns = [
    path('',LoginPage.as_view(),name='login'),

    # //////////////////////////////// ADMIN //////////////////////////
    path('ViewUser',User.as_view(),name='ViewUser'),
    path('sendFeedback',Feedback.as_view(),name='sendFeedback'), 
    path('viewcomplaint',ViewComplaint.as_view(),name='viewcomplaint'),
    path('adminhome',Adminhome.as_view(),name='adminhome'),
    # /////////////////////////////////////// USER /////////////////////////////////////
    path('registration/', registration.as_view(), name='registration'),

    path('send_complaint',Sendcomplaint.as_view(),name='send_complaint'),
    path('send_feedback',Sendfeedback.as_view(),name='send_feedback'),
    path('userhome',Userhome.as_view(),name='userhome'),
    path('ReplyView/<int:id>',ReplyView.as_view(),name='ReplyView'),
    path('acceptuser/<int:id>',acceptuser.as_view(),name='acceptuser'),
     path('rejectuser/<int:id>',rejectuser.as_view(),name='rejectuser'),
    path('Viewcomplaints',Userviewcomplant.as_view(),name='Viewcomplaints'),
    # path('complaintView/<int:id>',complaintView.as_view(),name='complaintView'),

    
]
