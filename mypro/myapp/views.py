from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from .models import Not_Approved,User,Student,Teacher,LeaveApp
from django.contrib.auth import authenticate,login,logout
from django.conf import settings
from django.core.mail import send_mail

# Create your views here.

#Admin Home
def home(request):
    return render(request,'index.html')

def logiin(request):
    if request.method == "POST":
        lusn = request.POST.get("lname")  # Get username from form
        pwd = request.POST.get("lpwd")  # Get password from form

        # Check if username exists
        if not User.objects.filter(username=lusn).exists():
            messages.error(request, "Username does not exist!")  # Alert for non-existing username
            return redirect(logiin)

        x = authenticate(username=lusn, password=pwd)  # Authenticate user

        if x is not None:
            if x.is_superuser:  # Check if admin
                login(request, x)
                request.session['a_id'] = x.id
                return redirect(admin_home)
            elif x.usertype == 'student':  # Check if student
                login(request, x)
                request.session['s_id'] = x.id
                return redirect(student_home)
            elif x.usertype == 'teacher':  # Check if teacher
                login(request, x)
                request.session['t_id'] = x.id
                return redirect(Teacher_home)
            else:
                login(request, x)
                return redirect("home")  # Default home page
        else:
            messages.error(request, "Incorrect password!")  # Alert for wrong password
            return redirect(logiin)

    return render(request, "login.html")

def register(request):
    if request.method=='POST':
        fn=request.POST['ffname']
        em=request.POST['uemail']
        ph=request.POST['uphone']
        dept=request.POST['dep']
        gen=request.POST['gender']
        dob=request.POST['udob']
        usr=request.POST['usname']
        pwd=request.POST['upwd']
        cpwd=request.POST['ucpwd']
        x=Not_Approved.objects.create(fullname=fn,email=em,phone=ph,department=dept,gender=gen,dob=dob,username=usr,password=pwd)
        if pwd==cpwd:
            x.save()
            return redirect(home)
        else:
           return render(request,'studentRegister.html')
    
    else:
        return render(request,'studentRegister.html')
    
def admin_home(request):
    return render(request,'admin_home.html')

def Add_teacher(request):
    if request.method=='POST':
        fn=request.POST['fname']
        em=request.POST['uemail']
        ph=request.POST['uphone']
        dept=request.POST['dep']
        qu=request.POST['qua']
        gen=request.POST['gender']
        dob=request.POST['udob']
        usr=request.POST['usname']
        pwd=request.POST['upwd']
        teach=User.objects.create_user(username=usr,password=pwd,usertype='teacher')
        teach_obj=Teacher.objects.create(teach_user=teach,fullname=fn,email=em,phone=ph,department=dept,username=usr,qualification=qu,gender=gen,dob=dob,password=pwd)
        teach_obj.save()
        return redirect(View_teacher)
    else:
        return render(request,'addTeacher.html')

def View_teacher(request):
    x=Teacher.objects.all()
    return render(request,'viewTeacher.html',{'y':x})


def View_student(request):
    x=Student.objects.all()
    return render(request,'viewStudent.html',{'stud':x})

def admin_approve(request):
    data=Not_Approved.objects.all()
    return render(request,'approve.html',{'app':data})

def approve(request,id):
    data=Not_Approved.objects.get(id=id)
    user_obj=User.objects.create_user(username=data.username,password=data.password,usertype='student')
    stud_obj=Student.objects.create(stud_user=user_obj,fullname=data.fullname,email=data.email,phone=data.phone,department=data.department,dob=data.dob,username=data.username,gender=data.gender,password=data.password)
    stud_obj.save()
    data.delete()
    return render(request,'approve.html')

def reject(request,id):
    data=Not_Approved.objects.get(id=id)
    data.delete()
    return render(request,'approve.html')
      
def delete_tech(request, id):
    y=User.objects.get(id=id)
    y.delete()
    return redirect('View_teacher')     

        
# Student home
def student_home(request):
    y=request.session['s_id']
    dat=User.objects.get(id=y)  #2-username
    stud=Student.objects.get(stud_user=dat.id)   #teacher object
    return render(request,'student_home.html',{'data':stud})
    
def stud_view_teacher(request):
    if request.method=='POST':
        d=request.POST['department']
        print(d)
        stud=Teacher.objects.filter(department=d)
        return render(request,'StudViewTeacher.html',{'stud':stud})
    else:
        return render(request,'StudViewTeacher.html')
    

def edit_stud_profile(request):
    y=request.session['s_id']
    teach=User.objects.get(id=y)
    s=Student.objects.get(stud_user=teach.id)
    return render(request,'editstudprofile.html',{'tech':s}) 
    
def edit_student(request,id):
    if request.method == "POST":
        fn=request.POST['fname']
        em=request.POST['uemail']
        ph=request.POST['uphone']
        dep=request.POST['dep']
        us=request.POST['uname']
        gen=request.POST['gender']
        d=request.POST['udob']
        pwd=request.POST['pwd']
        cpwd=request.POST['cpwd']
        old_obj=Student.objects.get(id=id)
        old_obj.fullname=fn
        old_obj.email=em
        old_obj.phone=ph
        old_obj.department=dep
        old_obj.gender=gen
        old_obj.dob=d
        old_obj.password=pwd
        old_obj.username=us
        old_obj.conf_password=cpwd
        
        
        user_data=old_obj.stud_user
        user_data.username=us
        
        if pwd==cpwd:
            user_data.set_password(pwd)
            user_data.save()
            old_obj.save()
            return redirect(edit_stud_profile)
        else:
            return HttpResponse("password doesnt match")
    else:
        data=Student.objects.get(id=id)
        return render(request,'editstudprofile.html',{'data':data})
    
def cancel(request):
    return redirect('student_home')
    return redirect(Teacher_home)
    

#teacher home

def Teacher_home(request):
    z=request.session['t_id']
    dat=User.objects.get(id=z)  #2-username
    teach=Teacher.objects.get(teach_user=dat.id)   #teacher object
    return render(request,'Teacher_home.html',{'data':teach})


def edit_teacher_pro(request):
    y=request.session['t_id']
    teach=User.objects.get(id=y)
    t=Teacher.objects.get(teach_user=teach.id)
    return render(request,'editproTeacher.html',{'tech':t}) 


def edit_teacher(request,id):
    if request.method == "POST":
        fn=request.POST['fname']
        em=request.POST['uemail']
        ph=request.POST['uphone']
        dep=request.POST['dep']
        q=request.POST['qua']
        gen=request.POST['gender']
        d=request.POST['udob']
        old_obj=Teacher.objects.get(id=id)
        old_obj.fullname=fn
        old_obj.email=em
        old_obj.phone=ph
        old_obj.department=dep
        old_obj.qualification=q
        old_obj.gender=gen
        old_obj.dob=d
        old_obj.save()
        return redirect(edit_teacher_pro)
    else:
        return render(request, "edit_teacher.html")

def cancell(request):
    return redirect(Teacher_home)

def view_student_teacher(request):
    if request.method=='POST':
        d=request.POST['department']
        print(d)
        stud=Student.objects.filter(department=d)
        return render(request,'viewstudTeacher.html',{'stud':stud})
    else:
        return render(request,'viewstudTeacher.html')
        

def logoutss(request):
    logout(request)
    return redirect(home)


def forget_password(request):
    if request.method == 'POST':
        em = request.POST['email']
        
        # Check if the email exists in the database
        if Teacher.objects.filter(email=em).exists():
            x = Teacher.objects.get(email=em)
            usn = x.username
            pwd = x.password  # Ideally, use Django's password reset method

            # Sending email
            sub = "Recover your password"
            msg = f"Username: {usn}\nPassword: {pwd}"  
            frm = settings.EMAIL_HOST_USER
            recv = ['shivani.k2125@gmail.com']  # Send email to the entered email
            send_mail(sub, msg, frm, recv)
            messages.success(request, "A password recovery email has been sent. Please check your inbox.")
            return render(request, 'login.html')
        elif Student.objects.filter(email=em).exists():
            y=Student.objects.get(email=em)
            us=y.username
            pd=y.password
            sub = "Recover your password"
            msg = f"Username: {us}\nPassword: {pd}"  
            frm = settings.EMAIL_HOST_USER
            recv = ['shivani.k2125@gmail.com'] 
            send_mail(sub, msg, frm, recv)
            messages.success(request, "A password recovery email has been sent. Please check your inbox.")
            return render(request, 'login.html')

        else:
            messages.error(request, "This email is not registered. Please try again.")
            return render(request, 'forget_password.html')  # Stay on the same page with error

    return render(request, 'forget_password.html')

def update(request,id):
    if request.method == "POST":
        fn=request.POST['fname']
        em=request.POST['uemail']
        ph=request.POST['uphone']
        dep=request.POST['dep']
        qua=request.POST['qua']
        us=request.POST['uname']
        gen=request.POST['gender']
        d=request.POST['udob']
        pwd=request.POST['pwd']
        cpwd=request.POST['cpwd']
        old_obj=Teacher.objects.get(id=id)
        old_obj.fullname=fn
        old_obj.email=em
        old_obj.phone=ph
        old_obj.department=dep
        old_obj.qualification=qua
        old_obj.gender=gen
        old_obj.dob=d
        old_obj.password=pwd
        old_obj.username=us
        old_obj.conf_password=cpwd
        
        user_data=old_obj.teach_user
        user_data.username=us
        
        if pwd==cpwd:
            user_data.set_password(pwd)
            user_data.save()
            old_obj.save()
            return redirect('View_teacher')
        else:
            return HttpResponse("password doesnt match")
    else:
        x=Teacher.objects.get(id=id)
        return render(request,'admin_teach_edit.html',{'tech':x})


def leavApplication(request):
    if request.method=="POST":
        na=request.POST['name']
        da=request.POST['date_application']
        nd=request.POST['no_of_days']
        fd=request.POST['from_date']
        td=request.POST['to_date']
        re=request.POST['reason']
        ch=request.POST['charge']
        
        stud_d=Student.objects.get(fullname=na)
        x=LeaveApp.objects.create(
            leav_stud=stud_d,
                name=na,
                doa=da,
                from_date=fd,
                to_date=td,
                no_of_days=nd,
                reason=re,
                teach_inch=ch)   
        x.save()
        messages.success(request, "Leave application submitted successfully!")
        return redirect('leavApplication') 
    else:
        stud_id=request.session['s_id']
        x=Student.objects.get(stud_user=stud_id)
        department=Teacher.objects.filter(department=x.department)
        return render(request,'leaveapplic.html',{'data':department,'leave':x})

def view_application(request):
    z=request.session['t_id']
    d=User.objects.get(id=z)
    tt=Teacher.objects.get(teach_user=d.id)
    data=LeaveApp.objects.get(teach_inch=tt.id)
    return render(request,'view_leaveapplication.html',{'data':data})

def leave_approve(request):
    return render(request,'')