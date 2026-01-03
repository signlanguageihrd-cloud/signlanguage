from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from signapp.models import *
from signapp.forms import *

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
            elif obj.Usertype == 'USER' :
                return HttpResponse('''<script>alert("Login successful");window.location='/userhome'</script>''')
            else:
                return HttpResponse('''<script>alert("Login successful");window.location='/'</script>''')
            
        except LoginTable.DoesNotExist:
            return HttpResponse('''<script>alert("invalid credentials ");window.location='/'</script>''')
    
    #////////////////////////////////ADMIN///////////////////////////////

class User(View):
    def get(self,request):
        obj=UserTable.objects.all()
        return render(request ,'Administration/ViewUser.html',{'key': obj})    
    
class acceptuser(View):
    def get(self,request,id):
        c=UserTable.objects.get(id=id)
        c.Login_id.Usertype="USER"
        c.Login_id.save()
        return redirect('/ViewUser')
    
class rejectuser(View):
    def get(self,request,id):
        c=UserTable.objects.get(id=id)
        c.Login_id.Usertype = "rejected"
        c.Login_id.save()
        return redirect('/ViewUser')    
        
class Feedback(View):
    def get(self,request):
        c=FeedbackTable.objects.all()
        return render(request, 'Administration/sendFeedback.html',{'feedback':c})    
    
class ViewComplaint(View):
    def get(self,request):
        obj=ComplaintTable.objects.all()
        return render(request,'Administration/viewcomplaint.html',{'complaint' : obj})   

class Adminhome(View):
    def get(self,request):
        return render(request,'Administration/adminhome.html') 
    
class ReplyView(View):
    def post(self,request,id):
        c=ComplaintTable.objects.get(id=id)
        d=ReplyForm(request.POST, instance=c)
        if d.is_valid():
          d.save()
          return redirect('/viewcomplaint')
#////////////////////////////////USER////////////////////////////////   

class registration(View):
    def get(self, request):
        return render(request, 'User/registeration.html')

    def post(self, request):
        c = UserForm(request.POST, request.FILES)
        print(c)
        if c.is_valid():
            user = c.save(commit=False)
            print(user)

            user.Login_id = LoginTable.objects.create(
                Username=user.EMail,
                Password=request.POST['password'],
                Usertype="pending"
            )
            user.save()
            return HttpResponse( '''<script> alert("Registered successfully"); window.location='/';</script>'''  )

        # 👇 IMPORTANT: handle invalid form
        return render(request, 'User/registeration.html', {'form': c})

class Sendcomplaint(View):
    def get(self,request):
        return render(request,'User/send_complaint.html')
    def post(self, request):
        complaint = request.POST.get('Complaint')
        userid = request.session['user_id']

        user = UserTable.objects.get(id=userid)

        ComplaintTable.objects.create(
            USER_ID=user,
            Complaint=complaint
        )

        return redirect('/Viewcomplaints')
    

# class complaintView(View):
#     def post(self,request,id):
#         c=UserTable.objects.get(Login_id__id=request.session[''])
#         d=complaintForm(request.POST)
#         if d.is_valid():
#           d.save()
#           return redirect('/viewcomplaints')    

class Sendfeedback(View):
    def get(self,request):
        return render(request,'User/send_feedback.html') 
    def post(self,request):
        c=feedbackform(request.POST)
        if c.is_valid():
           f=c.save(commit=False)
           f.USER_ID=UserTable.objects.get(Login_id_id=request.session['user_id'])
           f.save()
        return redirect('/sendFeedback')
  

class Userhome(View):
    def get(self,request):
        return render(request,'User/userhome.html')   
    
class Userviewcomplant(View):
    def get(self,request):
        c=ComplaintTable.objects.all()
        return render(request,'User/Viewcomplaint.html',{'complaint':c})
    
    def post(self,request):
        c=complaintform(request.POST)
        if c.is_valid():
           f=c.save(commit=False)
           f.USER_ID=UserTable.objects.get(Login_id_id=request.session['user_id'])
           f.save()
        return redirect('/Viewcomplaint')