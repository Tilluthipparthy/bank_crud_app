from django.db import models



# Create your models here.

class createaccount(models.Model):
    create_acc_number=models.CharField(max_length=20,unique=True)
    acc_holder_name=models.CharField(max_length=100)
    acc_holder_age=models.IntegerField()
    acc_email = models.EmailField(unique=True, null=True, blank=True)
    acc_holder_pancard=models.FileField(default="image.jpeg")
    acc_holder_country=models.CharField(max_length=100)
    country_postalcode=models.IntegerField()
    balance=models.DecimalField(max_digits=8,decimal_places=2,default=0000.00)

    def __str__(self):
        return self.acc_holder_name

class login(models.Model):
    enter_email_id=models.EmailField(unique=True, null=True, blank=True)
    enter_your_name=models.CharField(max_length=100)

    def __str__(self):
        return self.enter_your_name
    

class OTPRequest(models.Model):
    email = models.EmailField(unique=True)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)  # Timestamp when OTP was generated
    is_verified = models.BooleanField(default=False)  # To track if OTP is verified

    def __str__(self):
        return self.email 
