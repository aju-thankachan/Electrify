from django.shortcuts import render
from Admin.models import *
from Guest.models import *

# Create your views here.

def sellerhome(request):
    userdata=tbl_seller.objects.get(id=request.session['sid'])
    return render(request,'Seller/SellerHome.html',{'Data':userdata})

def sellerprofile(request):
    profiledata=tbl_seller.objects.get(id=request.session['sid'])
    return render(request,'User/MyProfile.html',{'profile':profiledata})

def editprofile(request):
    editprofile=tbl_seller.objects.get(id=request.session['sid'])
    if request.method=="POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        address=request.POST.get("txt_address")

        editprofile.user_name=name
        editprofile.user_email=email
        editprofile.contact_number=contact
        editprofile.address=address
        editprofile.save()
        return render(request,"User/MyProfile.html",{'msg':"Updated"})
    else:
        return render(request,"User/EditProfile.html",{'editprofile':editprofile})

def changepassword(request):
   userdata=tbl_seller.objects.get(id=request.session['sid'])
   dbpass=userdata.user_password
   if request.method=="POST":
      old=request.POST.get("txt_password")
      new=request.POST.get("new_password")
      confirm=request.POST.get("confirm_password")
      if old==dbpass:
         if new==confirm:
            userdata.user_password=new
            userdata.save()
            return render(request,"User/MyProfile.html",{'msg':"Password Updated"})
         else:
            return render(request,"User/ChangePassword.html",{'msg':"Invalid Password"})
      else:
         return render(request,"User/ChangePassword.html",{'msg':"Invalid Password"})
      
   else:
      return render(request,"User/ChangePassword.html",{'data':userdata})