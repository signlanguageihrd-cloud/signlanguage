from django.http import HttpResponse
from django.shortcuts import render
from django.views import View

from signapp.models import LoginTable

# Create your views here.

class LoginPage(View):
    def get(self,request):
        return render(request,'login.html')
    
    def post(self,request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            obj=LoginTable.objects.get(Username=username, Password=password)
            request.session['user_id'] = obj.id
            if obj.Usertype == 'admin' :
                return HttpResponse('''<script>alert("Login successful");window.location='/adminhome'</script>''')
            elif obj.Usertype == 'user' :
                return HttpResponse('''<script>alert("Login successful");window.location='/adminhome'</script>''')
            else:
                return HttpResponse('''<script>alert("Login successful");window.location='/'</script>''')
            
        except LoginTable.DoesNotExist:
            return HttpResponse('''<script>alert("invalid credentials ");window.location='/'</script>''')
    
    #////////////////////////////////ADMIN///////////////////////////////

class User(View):
    def get(self,request):
        return render(request ,'Administration/ViewUser.html')    
    
class Feedback(View):
    def get(self,request):
        return render(request, 'Administration/sendFeedback.html')    
    
class ViewComplaint(View):
    def get(self,request):
        return render(request,'Administration/viewcomplaint.html')   

class Adminhome(View):
    def get(self,request):
        return render(request,'Administration/adminhome.html') 

#////////////////////////////////USER////////////////////////////////   

class Registration(View):
    def get(self,request):
        return render(request,'User/registration.html')  

class Sendcomplaint(View):
    def get(self,request):
        return render(request,'User/send_complaint.html')

class Sendfeedback(View):
    def get(self,request):
        return render(request,'User/send_feedback.html')   

class Userhome(View):
    def get(self,request):
        return render(request,'User/userhome.html')   