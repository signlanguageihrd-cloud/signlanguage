from django.db import models

# Create your models here.
class LoginTable(models.Model):
    Username = models.CharField(max_length=100,blank=True, null=True)
    Password = models.CharField(max_length=100,blank=True, null=True)
    Usertype = models.CharField(max_length=100,blank=True, null=True)
class UserTable(models.Model):
    Login_id = models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    Username =  models.CharField(max_length=100,blank=True, null=True)
    EMail =  models.CharField(max_length=100,blank=True, null=True)
    Age = models.IntegerField(null=True,blank=True)
    Dob =  models.DateField(null=True,blank=True)
    Place =  models.CharField(max_length=100,blank=True, null=True)
    Phoneno = models.BigIntegerField(null=True,blank=True)
class ComplaintTable (models.Model):
    USER_ID=  models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)  
    date = models.DateTimeField(null=True,blank=True,auto_now_add=True)
    Complaint = models.CharField(max_length=100,blank=True, null=True)
    Reply = models.CharField(max_length=100,blank=True, null=True)
class FeedbackTable (models.Model):
    USER_ID=  models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)  
    date = models.DateField(null=True,blank=True,auto_now_add=True)
    Feedback = models.CharField(max_length=100,blank=True, null=True)
    Rating = models.FloatField(null=True,blank=True)