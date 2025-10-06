from django.db import models
from django.contrib.auth.models import AbstractUser

class Not_Approved(models.Model):
    fullname=models.CharField(max_length=30)
    email=models.EmailField()
    department=models.CharField(max_length=40)
    phone=models.IntegerField()
    username=models.CharField(max_length=40)
    gender=models.CharField(max_length=20)
    password=models.CharField(max_length=20)
    dob=models.DateField()
    conf_password=models.CharField(max_length=20)
    
class User(AbstractUser):
    usertype=models.CharField(max_length=20,null=True,blank=False)
    
class Student(models.Model):
    stud_user=models.ForeignKey(User,on_delete=models.CASCADE)
    fullname=models.CharField(max_length=30)
    email=models.EmailField()
    department=models.CharField(max_length=40)
    phone=models.IntegerField()
    username=models.CharField(max_length=40)
    gender=models.CharField(max_length=20) 
    dob=models.DateField()
    password=models.CharField(max_length=20)
    conf_password=models.CharField(max_length=20)
    
class Teacher(models.Model):
    teach_user=models.ForeignKey(User,on_delete=models.CASCADE)
    fullname=models.CharField(max_length=30)
    email=models.EmailField()
    department=models.CharField(max_length=40)
    qualification=models.CharField(max_length=30)
    phone=models.IntegerField()
    username=models.CharField(max_length=40)
    gender=models.CharField(max_length=20) 
    dob=models.DateField()
    password=models.CharField(max_length=20)
    conf_password=models.CharField(max_length=20)
    
class LeaveApp(models.Model):
    leav_stud=models.ForeignKey(Student,on_delete=models.CASCADE)
    name=models.CharField(max_length=20)
    doa=models.DateField(null=True)
    from_date=models.DateField(null=True)
    to_date=models.DateField(null=True)
    no_of_days=models.IntegerField(null=True)
    teach_inch=models.CharField(max_length=20)
    reason=models.CharField(max_length=20)