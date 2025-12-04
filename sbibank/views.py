from django.shortcuts import render,HttpResponse,redirect
from .forms import accountpage
from .forms import loginpage
from .forms import updateform
from .models import createaccount
from .models import OTPRequest
import re



from django.contrib import messages
from .utils import mail_send
from datetime import timedelta
from django.utils import timezone





# # Create your views here.

def banknav(request):
     return render(request,"banknav.html")

def account_page(request):
     if request.method == 'GET':
          form1=accountpage()
          check=createaccount.objects.values_list("create_acc_number",flat=True)
          return render(request,"createaccpage.html",{"form":form1,"check":check})
     else:
          form1=accountpage(request.POST)
          
          if form1.is_valid():
               feild=form1.cleaned_data['create_acc_number']
               obj=createaccount.objects.values_list("create_acc_number",flat=True)
               if len(feild)==12 and feild not in obj and feild.isdigit():
                    form1.save()
                    return redirect('/loginpage')
               else:
                     return redirect('/create_page')
          else:
               return redirect('/create_page')
         


def loginmethod(request):
     if request.method=="GET":
         loginform2=loginpage()
         login_check_names=createaccount.objects.values_list("acc_holder_name",flat=True).order_by("id")
         login_check_accountnumber=createaccount.objects.values_list("create_acc_number",flat=True).order_by("id")

         return render(request,"login.html",{"loginform":loginform2,"logincheck1":list(login_check_names),"logincheck2":list(login_check_accountnumber)})
     else:
         loginform2=loginpage(request.POST)
         if loginform2.is_valid():
             x=loginform2.cleaned_data["enter_your_name"]
             y=createaccount.objects.values_list("acc_holder_name",flat=True)
             a=loginform2.cleaned_data["account_number"]
             b=createaccount.objects.values_list("create_acc_number",flat=True)
             
             
             if x in y and a in b and a.isdigit():
                 account_name=loginform2.cleaned_data['enter_your_name']
                 account_num =loginform2.cleaned_data['account_number']
                 account = createaccount.objects.get(create_acc_number=account_num)
                 if account_name==account.acc_holder_name and account_num==account.create_acc_number:
                    loginform2.save()
                    
                    return render(request, 'details.html', {'account': account})
                 else:
                     return redirect("/loginpage")
             else:
                 return redirect("/loginpage")
              
             
             
            
def update_balance(request):
     if request.method=="POST":
          depo_amt=(request.POST.get('depo_amount'))
          acc_number=request.POST.get('acc_num')
          account=createaccount.objects.get(create_acc_number=acc_number)
          if depo_amt.isdigit():
               depo_amt=int(depo_amt)
               account.balance+=depo_amt
               account.save()
               return redirect('details',demo=account.create_acc_number)
          else:
               return HttpResponse("<h1>please enter valid deposite amount</h1>")
          
          
     else:
          return redirect("/loginpage")
     

def withdraw(request):
     if request.method=="POST":
          withdraw_amount=(request.POST.get('with_amount'))
          acc_number=request.POST.get('with_acc_num')
          account=createaccount.objects.get(create_acc_number=acc_number)
          if withdraw_amount.isdigit():
               withdraw_amount=int(withdraw_amount)
               if withdraw_amount<=account.balance:
                    account.balance-=withdraw_amount
                    account.save()
                    return redirect('details',demo=account.create_acc_number)
               else:
                    return redirect('details',demo=account.create_acc_number)
          else:
               return redirect('details',demo=account.create_acc_number)
     
          



def details(request, demo):
    account = createaccount.objects.get(create_acc_number=demo)
    return render(request, 'details.html', {'account':account})

def delete(request,demo):
     delete=createaccount.objects.get(create_acc_number=demo)
     delete.delete()
     return redirect("/loginpage")


def update(request,demo):
      account = createaccount.objects.get(create_acc_number=demo)
      
      if request.method == "GET":
          form1=updateform(instance=account)
         
          return render(request,"update_acc.html",{"form":form1})

         
      else:
         form1 = updateform(request.POST, instance=account)
         if form1.is_valid():
          form1.save()
          return redirect('/loginpage')
         else:
              return render(request,"update_acc.html",{"form":form1})

    

def page_render(request):
     return render(request,"otp.html")



'''def otp_sending(request):
     if request.method=="POST":
          get_user_mail=request.POST.get("user_email_address")
          pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
          if re.match(pattern, get_user_mail):
               request.session['user_email_address']=get_user_mail
               checking_database=OTPRequest.objects.filter(email=get_user_mail).first()
               if checking_database:
                    resending_otp=mail_send(get_user_mail)
                    checking_database.otp=str(resending_otp)
                    checking_database.save()
                    messages.success(request,"your otp resend to your mail")
                    return render(request,'otp_verify.html')
               else:
                    sending_otp=mail_send(get_user_mail)
                    if sending_otp:
                         OTPRequest.objects.update_or_create(email=get_user_mail,otp=str(sending_otp))
                         messages.success(request,"your otp has send to your mail")
                         return render(request,'otp_verify.html')
          else:
               return render(request,"otp.html")
     else:
          return render(request,"otp.html")

def otp_verification(request):
     if request.method=="POST":
          entered_otp=request.POST.get('otp_number')
          user_email=OTPRequest.objects.get(email=request.session.get('user_email_address'))
          if entered_otp==user_email.otp:
               user_email.is_verified=True
               user_email.save()
               return render(request,'otp_thanks.html')
          else:
               messages.error(request,"your otp is not correct")
               return render(request,'otp_verify.html')'''













   
    

          






    
          

    
    
           
          
      





  

    

    
    
  
    

   


   
    



    



    
    
    




    
        
     

        
    




