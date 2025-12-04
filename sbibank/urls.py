from django.urls import path
from sbibank import views

urlpatterns=[
   
    path("",views.account_page,name="create_page"),
    path("loginpage/",views.loginmethod,name="loginpage"),
    path('update_balance/', views.update_balance, name='update'),
    path('withdraw_balance/',views.withdraw,name="withdraw"),
    path('details/<str:demo>/',views.details,name="details"),
    path('delete/<str:demo>/',views.delete,name="dele"),
    path('update/<str:demo>/',views.update,name="update_acc"),
    path("bank/",views.banknav,name="bank"),
 ]
'''path('sending_otp',views.otp_sending,name="sending_otp"),
    path('page_render',views.page_render,name='page_render'),
    path('otp_verification',views.otp_verification,name='otp_verification')'''
