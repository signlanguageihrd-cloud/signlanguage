from django.forms import ModelForm

from .models import *


class ReplyForm(ModelForm):
    class Meta:
        model=ComplaintTable
        fields=['Reply']

class complaintForm(ModelForm):
    class Meta:
        model=ComplaintTable
        fields=['Complaint']        


class UserForm(ModelForm):
    class Meta:
        model=UserTable
        fields=['Username','EMail','Age','Dob','Place','Phoneno']

class userform(ModelForm):
    class Meta:
        model=ComplaintTable
        fields=['Complaint']
       


class feedbackform(ModelForm):
    class Meta:
        model=FeedbackTable
        fields=['Feedback','Rating']       


class complaintform(ModelForm):
    class Meta:
        model=ComplaintTable
        fields=['Complaint','USER_ID']         