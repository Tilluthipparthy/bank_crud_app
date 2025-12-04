import random
from django.core.mail import send_mail
from django.conf import settings
 

def create_otp():
 otp=random.randint(1000,9999)
 return otp

def mail_send(user_mail):
 send_otp=create_otp()
 subject=f"your four digit otp={send_otp}"
 from_email=settings.DEFAULT_FROM_EMAIL
 send_mail(send_otp,subject,from_email,[user_mail])
 return send_otp
