from django.urls import path
from myapp import views



urlpatterns = [
    path('',views.home,name="home"),
    path('log',views.logiin,name="logiin"),
    path('reg',views.register,name="register"),
    path('admin',views.admin_home,name="admin_home"),
    path('addteach',views.Add_teacher,name="Add_teacher"),
    path('viewteach',views.View_teacher,name="View_teacher"),
    path('viewstudent',views.View_student,name="View_student"),
    path('approvestud',views.admin_approve,name="admin_approve"),
    path('approv/<int:id>/',views.approve,name="approve"),
    path('rej/<int:id>',views.reject,name="reject"),
    
    path('studhome',views.student_home,name="student_home"),
    path('editProstud',views.edit_stud_profile,name="edit_stud_profile"),
    path('studviewteach',views.stud_view_teacher,name="stud_view_teacher"),
    path('editstud/<int:id>',views.edit_student,name="edit_student"),
    
    path('teacherhome',views.Teacher_home,name="Teacher_home"),
    path('editproteacher',views.edit_teacher_pro,name="edit_teacher_pro"),
    path('viewstudteacher',views.view_student_teacher,name="view_student_teacher"),
    path('edittech/<int:id>',views.edit_teacher,name="edit_teacher"),
            
    path('out',views.logoutss,name="logoutss"),
    
    path('cancel',views.cancel,name="cancel"),
    path('cancell',views.cancell,name="cancell"),
    
    path('dele/<int:id>',views.delete_tech,name="delete_tech"),
    
    path('forget',views.forget_password,name="forget_password"),
    
    path('tech/<int:id>',views.update,name="update"),
    
    path('leave',views.leavApplication,name="leavApplication"),
    
    path("view_leave",views.view_application,name="view_application"),
    
]
